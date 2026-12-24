"""只读核对同帧率、原速、单轨硬切的剪辑单。帧区间左闭右开。"""

import argparse
import csv
import sys
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

FIELDS = "版本,镜号,类型,素材,素材帧数,源入帧,源出帧,成片入帧".split(",")


def positive_int(value):
    number = int(value)
    if number <= 0:
        raise argparse.ArgumentTypeError("帧数必须为正整数")
    return number


def frame_rate(value):
    try:
        rate = Fraction(value)
    except (ValueError, ZeroDivisionError):
        raise argparse.ArgumentTypeError("帧率示例 30 或 30000/1001") from None
    if rate <= 0:
        raise argparse.ArgumentTypeError("帧率必须为正")
    return rate


def read_rows(path):
    groups = defaultdict(list)
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream, strict=True)
        if next(reader, None) != FIELDS:
            raise ValueError("表头应为 " + ",".join(FIELDS))
        for row in reader:
            if not row:
                continue
            values = [item.strip() for item in row]
            if len(values) != len(FIELDS) or not all(values):
                raise ValueError(f"第 {reader.line_num} 行列数不对或有空值")
            version, shot, kind, source = values[:4]
            try:
                frames, start, end, target = map(int, values[4:])
            except ValueError:
                raise ValueError(f"第 {reader.line_num} 行的帧数和帧号须为整数") from None
            if not (0 <= start < end <= frames and target >= 0):
                raise ValueError(f"第 {reader.line_num} 行的源区间或成片入帧越界")
            groups[version].append((shot, kind, source, frames, start, end, target))
    if not groups:
        raise ValueError("没有镜头数据")
    return groups


def check(groups, args):
    lengths = {}
    errors = []
    for version, rows in groups.items():
        cursor = 0
        seen = set()
        for index, (shot, kind, source, frames, start, end, target) in enumerate(rows):
            label = f"{version} 版镜头 {shot}"
            if shot in seen:
                errors.append(f"{label} 镜号重复")
            seen.add(shot)
            if lengths.setdefault(source, frames) != frames:
                errors.append(f"{label} 同一素材的帧数不一致，请核对相对路径")
            if target != cursor:
                issue = "空缺" if target > cursor else "重叠或顺序有误"
                errors.append(f"{label} {issue}，应从第 {cursor} 帧开始，表中为 {target}")
            cursor = target + end - start
            if args.outro_frames and kind == "后贴":
                if index != len(rows) - 1:
                    errors.append(f"{label} 后贴应为最后一段")
                if start != 0 or end != frames or frames != args.outro_frames:
                    errors.append(f"{label} 应使用完整的 {args.outro_frames} 帧后贴")
        if args.outro_frames and rows[-1][1] != "后贴":
            errors.append(f"{version} 版末段缺少后贴")
        if args.total_frames and cursor != args.total_frames:
            errors.append(f"{version} 版末段结束于 {cursor}，目标为 {args.total_frames} 帧")
        seconds = cursor / args.fps
        print(f"{version} 版 · {len(rows)} 段 · 结束位置 {cursor} 帧 · {float(seconds):.6f} 秒")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path, help="UTF-8 剪辑单")
    parser.add_argument("--fps", required=True, type=frame_rate, help="时间线帧率")
    parser.add_argument("--total-frames", type=positive_int, help="每版目标总帧数")
    parser.add_argument("--outro-frames", type=positive_int, help="每版末尾的完整后贴帧数")
    args = parser.parse_args()
    try:
        groups = read_rows(args.csv)
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
    errors = check(groups, args)
    for error in errors:
        print(error, file=sys.stderr)
    if errors:
        return 1
    print("剪辑单所检项目通过，未读取媒体文件。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
