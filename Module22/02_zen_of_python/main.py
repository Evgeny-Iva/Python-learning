# TODO здесь писать код
def speakers(speakers_file):
    for line in reversed(list(speakers_file)):
        print(line)


speakers_file = open('zen.txt')
speakers(speakers_file)
speakers_file.close()