def merge_txt(path1, path2, save_path):
    with open(path1, 'r', encoding='utf-8') as f:
        lines1 = f.readlines()

    with open(path2, 'r', encoding='utf-8') as f:
        lines2 = f.readlines()

    with open(save_path, 'w', encoding='utf-8') as f:
        for k in lines1:
            if k.startswith('--'):
                continue
            else:
                f.write(k)
        for v in lines2:
            if v.startswith('--'):
                continue
            else:
                f.write(v)


def main():
    path1 = './.gist/mine.txt'
    path2 = './.gist/zjyd1.txt'
    save_path = './yidong.txt'
    merge_txt(path1, path2, save_path)


if __name__ == '__main__':
    main()
