#!/usr/bin/env python3
"""
云计算实验程序
作者：[您的姓名]
学号：[您的学号]
"""

import sys
import datetime

class CloudComputingDemo:
    """云计算演示类"""
    
    def __init__(self, student_name, student_id):
        self.student_name = student_name
        self.student_id = student_id
        self.created_time = datetime.datetime.now()
    
    def show_info(self):
        """显示学生信息"""
        print("=" * 50)
        print("云计算实验程序")
        print("=" * 50)
        print(f"学生姓名: {self.student_name}")
        print(f"学号: {self.student_id}")
        print(f"创建时间: {self.created_time}")
        print("-" * 50)
    
    def calculate_fibonacci(self, n):
        """计算斐波那契数列"""
        if n <= 0:
            return []
        elif n == 1:
            return [0]
        elif n == 2:
            return [0, 1]
        
        fib = [0, 1]
        for i in range(2, n):
            fib.append(fib[i-1] + fib[i-2])
        return fib
    
    def run_demo(self):
        """运行演示"""
        self.show_info()
        
        # 计算斐波那契数列
        print("斐波那契数列前10项:")
        fib_seq = self.calculate_fibonacci(10)
        for i, num in enumerate(fib_seq):
            print(f"F({i}) = {num}")
        
        print("\nGit 和 GitHub 学习要点:")
        points = [
            "1. git init - 初始化仓库",
            "2. git add - 添加文件到暂存区",
            "3. git commit - 提交更改",
            "4. git push - 推送到远程仓库",
            "5. git pull - 从远程拉取更新",
            "6. git branch - 分支管理",
            "7. git merge - 合并分支"
        ]
        for point in points:
            print(point)
        
        print("\n" + "=" * 50)
        # 调用新增功能
        additional_feature()
        print("实验完成！")
        print("=" * 50)

def main():
    # 请在此处填写您的信息
    demo = CloudComputingDemo(
        student_name="[您的姓名]",
        student_id="[您的学号]"
    )
    demo.run_demo()

if __name__ == "__main__":
    main()

def additional_feature():
    """新增功能：计算阶乘"""
    print("\n" + "-" * 50)
    print("新增功能：阶乘计算")
    print("-" * 50)
    
    def factorial(n):
        if n <= 1:
            return 1
        return n * factorial(n-1)
    
    for i in range(1, 6):
        print(f"{i}! = {factorial(i)}")
    
    print("-" * 50)

# 在 run_demo 方法中添加调用
# 找到 demo.run_demo() 并在最后添加：
# additional_feature()
