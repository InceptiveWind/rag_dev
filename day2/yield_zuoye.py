
def read_large_file(file_path, encoding='utf-8'):
    """
    按行读取大文件的生成器函数

    Args:
        file_path: 文件路径
        encoding: 文件编码，默认utf-8

    Yields:
        str: 文件的每一行内容（去除换行符）
    """
    with open(file_path, 'r', encoding=encoding) as file:
        for line in file:
            yield line.rstrip('\n')  # 示例使用


if __name__ == '__main__':
    import sys

    if len(sys.argv) < 2:
        print("使用方法: python file_reader.py <文件路径>")
        sys.exit(1)

    file_path = sys.argv[1]

    try:
        # 逐行读取文件，内存占用极低
        line_count = 0
        for line in read_large_file(file_path):
            line_count += 1
            # 这里可以处理每一行数据
            if line_count <= 10:  # 只打印前10行作为示例
                print(f"行 {line_count}: {line}")
            elif line_count == 11:
                print("... (后续行省略)")

        print(f"\n文件读取完成，共 {line_count} 行")

    except FileNotFoundError:
        print(f"错误: 文件 '{file_path}' 不存在")
    except Exception as e:
        print(f"读取文件时出错: {e}")