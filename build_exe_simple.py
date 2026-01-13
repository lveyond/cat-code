#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
代码猫 - 简化打包脚本
直接打包主程序，不使用启动脚本（更简单可靠）
"""

import os
import sys
import subprocess

def main():
    print("=" * 60)
    print("🐱 代码猫 - 简化打包工具")
    print("=" * 60)
    print("\n此脚本直接打包主程序 cat-code.py")
    print("打包后的exe会显示控制台窗口（这是正常的）")
    print("\n💡 提示：建议使用虚拟环境打包，避免影响其他Python项目")
    print("   如果使用 简单打包.bat，会自动询问是否使用虚拟环境")
    print()
    
    # 检查 PyInstaller
    try:
        import PyInstaller
        # 检查 pyinstaller 命令是否可用
        try:
            result = subprocess.run(["pyinstaller", "--version"], 
                                  capture_output=True, 
                                  text=True, 
                                  timeout=5)
            if result.returncode != 0:
                raise FileNotFoundError
        except (FileNotFoundError, subprocess.TimeoutExpired):
            # 如果命令不可用，尝试使用 python -m PyInstaller
            print("⚠️ pyinstaller 命令不可用，将使用 python -m PyInstaller")
            use_module = True
        else:
            use_module = False
    except ImportError:
        print("❌ 未找到 PyInstaller")
        install = input("是否自动安装? [Y/n]: ").strip().lower()
        if install != 'n':
            print("正在安装 PyInstaller...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])
            print("✅ PyInstaller 安装完成")
        else:
            print("💡 请手动安装: pip install pyinstaller")
            return
        use_module = True
    
    # 打包命令
    # 优先使用 python -m PyInstaller（更可靠）
    base_cmd = [sys.executable, "-m", "PyInstaller"]
    
    # 添加数据文件
    add_data_files = ["README.md;."]
    
    # 如果存在streamlit配置文件，也包含进去
    if os.path.exists(".streamlit/config.toml"):
        add_data_files.append(".streamlit/config.toml;.streamlit")
    
    cmd = base_cmd + [
        "--name", "代码猫",
        "--onefile",
        "--console",  # 显示控制台窗口
        "--hidden-import", "streamlit",
        "--hidden-import", "streamlit.web.cli",
        "--hidden-import", "streamlit.runtime",
        "--hidden-import", "requests",
        "--collect-all", "streamlit",
        "--collect-all", "altair",
        "--collect-all", "pandas",
        "--collect-all", "numpy",
        "--clean",
        "cat-code.py"
    ]
    
    # 添加数据文件
    for data_file in add_data_files:
        cmd.insert(-1, "--add-data")
        cmd.insert(-1, data_file)
    
    print("📦 开始打包...")
    print("⏳ 这可能需要几分钟，请耐心等待...\n")
    
    try:
        subprocess.check_call(cmd)
        print("\n" + "=" * 60)
        print("✅ 打包完成！")
        print("=" * 60)
        print("\n📁 文件位置: dist\\代码猫.exe")
        print("\n💡 使用说明:")
        print("   - 双击运行exe，会显示控制台窗口")
        print("   - 浏览器会自动打开 http://localhost:8502")
        print("   - 关闭控制台窗口会停止应用")
        print("\n" + "=" * 60)
    except subprocess.CalledProcessError as e:
        print(f"\n❌ 打包失败: {str(e)}")
        print("\n💡 可能的原因:")
        print("   1. 缺少依赖: pip install -r requirements-minimal.txt")
        print("   2. PyInstaller版本问题: pip install --upgrade pyinstaller")
        return False
    
    return True

if __name__ == "__main__":
    main()
