import copy


def read_txt(path):
    with open(path, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    data_list = []
    ch_list = []
    for l in lines:
        ll = l.replace('\n', '')
        if ll.find(',#genre#') > -1 or ll == '' or ll.startswith('--'):
            continue
        c = ll.split(',')
        if len(c) == 2 and c[1].startswith('http'):
            ch = c[0]
            urls = c[1].split('#')
            if ch not in ch_list:
                ch_list.append(ch)
                data_list.append({
                    'ch': ch,
                    'urls': urls
                })
            else:
                for d in data_list:
                    if d['ch'] == ch:
                        d['urls'].extend(urls)
                        # break
        else:
            print('error:', ll)
    return data_list, ch_list


def list_add(path1, path2):
    t2, p2 = read_txt(path1)
    t1, p1 = read_txt(path2)
    # t3 = copy.deepcopy(t2)

    print(f'路径1频道数(根据名称去重):{len(t1)}\n路径2频道数(根据名称去重):{len(t2)}')
    for i in range(len(t1)):
        if t1[i]['ch'] in p2:
            for j in range(len(t2)):
                if t2[j]['ch'] == t1[i]['ch']:
                    for k in t1[i]['urls']:
                        if k not in t2[j]['urls']:
                            t2[j]['urls'].append(k)
        else:
            t2.append(t1[i])
    print('合并后频道数(根据名称去重):', len(t2))
    return t2


def deal_data(path1, path2, output_path):
    # 无脑合并
    f1 = list_add(path1, path2)
    # f1 = sorted(f1, key=lambda x: x['ch'])
    # f1 = sorted(f1, key=lambda x: '1' if str(x['ch']).find('卫视') > -1 or str(x['ch']).find('CCTV') > -1 else x['ch'])
    print(f1)
    with open(output_path, 'w', encoding='utf-8') as f:
        for k in f1:
            url_re = k['urls']
            # url_re = list(reversed(k['urls']))
            for v in url_re:
                f.write(k['ch'] + ',' + v + '\n')


def run(path_list, output_path):
    if len(path_list) < 2:
        print('请输入至少两个路径')
        return
    for i in range(1, len(path_list)):
        if i == 1:
            p1 = path_list[i - 1]
        else:
            p1 = f'./.gist/dist/{i - 1}.txt'
        p2 = path_list[i]
        if i == len(path_list) - 1:
            o = output_path
        else:
            o = f'./.gist/dist/{i}.txt'
        deal_data(p1, p2, o)


def deal_template(path1, path2):
    data_list, ch_list = read_txt(path1)
    with open(path2, 'w', encoding='utf-8') as f:
        for k in data_list:
            url_re = k['urls']
            f.write(k['ch'] + ',' + url_re[0] + '\n')


def main():
    deal_template('./.gist/dist.txt', './.gist/template.txt')
    output_path = './.gist/dist.txt'
    path_list = [
        './.gist/template.txt',
        './.gist/mine.txt',
        './.gist/zjyd1.txt',
        './.gist/zjyd.txt',
        './.gist/jiaxing.txt',
        './.gist/xisohi_mobile.txt'
    ]
    # path_list = [
    #     './new_yd.txt',
    #     './.gist/dist.txt',
    # ]
    run(path_list, output_path)


if __name__ == '__main__':
    main()
