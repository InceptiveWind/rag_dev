import time
import os


class Document:
    def __init__(self, file_path="", file_name=""):
        self.file_path = file_path
        self.file_name = file_name

    def read_file(self):
        with open(self.file_path + "/" + self.file_name, "r") as file:
            for line in file: \
                    print(line)

    def rename(self, new_name):
        os.rename(self.file_path + "/" + self.file_name, self.file_path + "/" + new_name)

    def get_name(self):
        return self.file_name

    def get_file_type(self):
        _, file_type = os.path.splitext(self.file_name)
        return file_type

    def get_size(self):
        return os.stat(self.file_path + "/" + self.file_name).st_size

    def get_create_date(self):
        return os.stat(self.file_path + "/" + self.file_name).st_ctime

    def get_modify_date(self):
        return os.stat(self.file_path + "/" + self.file_name).st_mtime


if __name__ == '__main__':
    file_path = "D:/002_zoomlion"
    file_name = "FeiQ.exe"

    file_aa = Document(file_path, file_name)
    print(file_aa.get_name())
    print(file_aa.get_size()/1024/1000)
    print(file_aa.get_file_type())
    print("创建时间：" + time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(file_aa.get_create_date())))
    print("修改时间：" + time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(file_aa.get_modify_date())))
