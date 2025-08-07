import configparser

def readdata(file_path):
    con = configparser.ConfigParser()
    con.read(file_path)
    return con

properties = readdata(r"C:\Users\lenovo\PycharmProjects\PageObjectModelframework\config\config.ini")
