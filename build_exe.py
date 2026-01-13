#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
代码猫 - 打包脚本
使用 PyInstaller 将应用打包为可执行文件
"""

import os
import sys
import subprocess

def check_pyinstaller():
    """检查是否安装了 PyInstaller"""
    try:
        import PyInstaller
        return True
    except ImportError:
        return False

def install_pyinstaller():
    """安装 PyInstaller"""
    print("📦 正在安装 PyInstaller...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])
    print("✅ PyInstaller 安装完成")

def build_exe():
    """打包应用为可执行文件"""
    print("=" * 60)
    print("🐱 代码猫 - 打包工具")
    print("=" * 60)
    
    # 检查 PyInstaller
    if not check_pyinstaller():
        print("❌ 未找到 PyInstaller")
        install_choice = input("是否自动安装 PyInstaller? [Y/n]: ").strip().lower()
        if install_choice != 'n':
            install_pyinstaller()
        else:
            print("💡 请手动安装: pip install pyinstaller")
            return
    
    # 打包配置
    app_name = "代码猫"
    main_script = "cat-code.py"
    icon_file = None  # 如果有图标文件，可以指定路径
    
    # 直接打包主程序（最简单可靠）
    use_launcher = False
    print("\n💡 提示：直接打包主程序 cat-code.py（最简单可靠）")
    
    # 添加数据文件
    add_data_files = ["README.md;."]
    
    # 如果存在streamlit配置文件，也包含进去
    if os.path.exists(".streamlit/config.toml"):
        add_data_files.append(".streamlit/config.toml;.streamlit")
    
    # PyInstaller 命令
    # 注意：Streamlit需要控制台窗口来显示启动信息和错误
    cmd = [
        "pyinstaller",
        "--name", app_name,
        "--onefile",  # 打包为单个文件
        # 不使用 --windowed，保留控制台窗口以便查看错误
        "--console",  # 显示控制台窗口
        "--hidden-import", "streamlit",
        "--hidden-import", "streamlit.web.cli",
        "--hidden-import", "streamlit.runtime",
        "--hidden-import", "requests",
        "--collect-all", "streamlit",  # 收集streamlit的所有依赖
        "--collect-all", "altair",  # streamlit依赖
        "--collect-all", "pandas",  # streamlit依赖
        "--collect-all", "numpy",  # streamlit依赖
        "--clean",  # 清理临时文件
        main_script
    ]
    
    # 添加数据文件
    for data_file in add_data_files:
        cmd.insert(-1, "--add-data")
        cmd.insert(-1, data_file)
    
    # 如果有图标文件
    if icon_file and os.path.exists(icon_file):
        cmd.extend(["--icon", icon_file])
    
    # 添加版本信息（可选）
    version_info = """
# UTF-8
VSVersionInfo(
  ffi=FixedFileInfo(
    filevers=(1, 0, 0, 0),
    prodvers=(1, 0, 0, 0),
    mask=0x3f,
    flags=0x0,
    OS=0x40004,
    fileType=0x1,
    subtype=0x0,
    date=(0, 0)
  ),
  kids=[
    StringFileInfo(
      [
      StringTable(
        u'040904B0',
        [StringStruct(u'CompanyName', u'吕滢'),
        StringStruct(u'FileDescription', u'代码猫 - AI代码助手'),
        StringStruct(u'FileVersion', u'1.0.0.0'),
        StringStruct(u'InternalName', u'cat-code'),
        StringStruct(u'LegalCopyright', u'Copyright © 2026 吕滢'),
        StringStruct(u'OriginalFilename', u'代码猫.exe'),
        StringStruct(u'ProductName', u'代码猫'),
        StringStruct(u'ProductVersion', u'1.0.0.0')])
      ]), 
    VarFileInfo([VarStruct(u'Translation', [1033, 1200])])
  ]
)
"""
    
    print(f"\n📦 开始打包应用...")
    print(f"   主程序: {main_script}")
    print(f"   输出名称: {app_name}.exe")
    print(f"\n⏳ 这可能需要几分钟，请耐心等待...\n")
    
    try:
        subprocess.check_call(cmd)
        print("\n" + "=" * 60)
        print("✅ 打包完成！")
        print("=" * 60)
        print(f"\n📁 可执行文件位置: dist/{app_name}.exe")
        print(f"\n💡 提示:")
        print(f"   - 可以将 {app_name}.exe 分发给其他用户")
        print(f"   - 双击运行exe，会显示控制台窗口（这是正常的）")
        print(f"   - 浏览器会自动打开 http://localhost:8502")
        print(f"   - 关闭控制台窗口会停止应用")
        print(f"   - 如果exe无法启动，请查看控制台错误信息")
        print("\n💡 提示：如果遇到问题，可以使用 build_exe_simple.py（更简单）")
        print("\n" + "=" * 60)
    except subprocess.CalledProcessError as e:
        print(f"\n❌ 打包失败: {str(e)}")
        print("\n💡 可能的原因:")
        print("   1. PyInstaller 版本问题，尝试: pip install --upgrade pyinstaller")
        print("   2. 缺少依赖，确保已安装所有依赖")
        print("   3. 文件路径问题，确保在项目根目录运行")
        return False
    
    return True

if __name__ == "__main__":
    build_exe()
