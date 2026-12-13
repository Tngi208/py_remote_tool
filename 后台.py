from socket import*  #导入网络编程模块
sha = socket()   #创建套接字
sha.bind(('0.0.0.0',8087))#绑定到本地ip指定端口
sha.listen()   #监听
s, addr = sha.accept()  #把监听到的ip传给另一个套接字
print(addr)  #打印ip

print('1.关机2.重启3.拍照')
choice = input('请选择')
s.send(choice.encode()) #把选择编成二进制发送

if choice == '3':
    file_size =int(s.recv(1024).decode())#把文件大小二进制转字符串，再转数字
    s.send('ok'.encode())#回复确认

    curl_size = 0#刻度为0
    with open('2.png','wb')as file:#wb只写
        while cur_size < file_size:
            data =s.recv(1024)#一点点接收
            file.write(data)#写入文件
            curl_size += len(data)
