import json


def count(doc):

    if type(doc) == dict:
        summ = 0
        ignore = False
        for k, v in doc.items():
            if v == "red":
                ignore = True
            summ += count(v)
        return 0 if ignore else summ
    elif type(doc) == int:
        return doc
    elif type(doc) == str:
        return 0
    elif type(doc) == list:
        summ = 0
        for v in doc:
            summ += count(v)
        return summ
    else:
        raise ValueError


def main():
    with open('input.txt') as inputtxt:
        doc = json.load(inputtxt)
        print("Part two: ", count(doc))


if __name__ == "__main__":
    main()
