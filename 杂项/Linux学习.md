### 创建虚拟机，网络连接方式：

1.桥连接：linux可以和其他的系统通信，但可能造成ip冲突

2.NAT: 网络地址转换方式，linux可以访问外网，不会造成ip冲突，但外网无法访问linux。

3.主机模式：linux是一个独立的主机，不能访问外网。

### 基础命令

1.ls命令

>ls  [-a -l  -h]  [linux路径]
>
>-a选项：表示all，列出全部文件，包括隐藏文件/文件夹
>
>-l 选项：表示以列表形式展示内容，展示更多信息
>
>可以混用：ls -l -a 或 ls -la 或 ls -al
>
>-h选项：表示以易于阅读的方式，列出文件大小

2.cd 命令，更改当前工作目录，Change Directory

>cd  [linux路径]
>
>· cd命令无需选项，只有参数
>
>· cd命令直接执行，不写参数，则回到HOME目录

3.pwd命令：Print Work Directory，查看工作目录

4.相对路径与绝对路径

>绝对路径：以根目录为起点，cd /home/itheima/Desktop
>
>相对路径：以当前目录为起点，cd Desktop

5.特殊路径符

![image-20260707223224814](C:\Users\ASUS\AppData\Roaming\Typora\typora-user-images\image-20260707223224814.png)

6.mkdir命令, Make Directory，创建新文件夹

>mkdir  [-p]  linux路径
>
>参数必填，创建文件夹的目录，相对路径和绝对路径均可
>
>-p选填，表示自动创建不存在的父目录，适用于创建连续多层级的目录

