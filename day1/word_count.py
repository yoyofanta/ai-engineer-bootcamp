def count_words(filename):
    with open(filename, "r", encoding="utf-8") as f:
        text = f.read()

    # 全部转成小写
    text = text.lower()

    # 简单去掉标点符号
    for ch in [".", ",", "!", "?", ":", ";", "(", ")", '"', "'"]:
        text = text.replace(ch, "")

    # 按空格切分成单词列表
    words = text.split()

    # 统计词频
    word_count = {}
    for word in words:
        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1

    return word_count


def print_top_words(word_count, top_n=10):
    # 按词频从高到低排序
    sorted_words = sorted(word_count.items(), key=lambda x: x[1], reverse=True)

    print(f"出现次数最多的前 {top_n} 个单词：")
    for word, count in sorted_words[:top_n]:
        print(f"{word}: {count}")


if __name__ == "__main__":
    filename = "sample.txt"
    result = count_words(filename)
    print_top_words(result)