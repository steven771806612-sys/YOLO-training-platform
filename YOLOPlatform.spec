# -*- mode: python ; coding: utf-8 -*-
"""
PyInstaller 配置文件
用于自定义打包选项
"""

block_cipher = None

# 分析阶段
a = Analysis(
    ['src/main.py'],
    pathex=[],
    binaries=[],
    datas=[
        ('config.yaml', '.'),                    # 配置文件
        ('resources', 'resources'),              # 资源目录
        ('README.md', '.'),                      # 文档
        ('QUICKSTART.md', '.'),
    ],
    hiddenimports=[
        # PySide6
        'PySide6.QtCore',
        'PySide6.QtGui',
        'PySide6.QtWidgets',
        'PySide6.QtSql',
        
        # SSH/SFTP
        'paramiko',
        'paramiko.client',
        'paramiko.sftp_client',
        
        # 图像处理
        'cv2',
        'PIL',
        'PIL.Image',
        
        # 数据处理
        'numpy',
        'yaml',
        'sqlite3',
        
        # 哈希
        'imagehash',
        
        # 项目模块
        'src.config',
        'src.models',
        'src.repositories',
        'src.services',
        'src.core',
        'src.ui',
        'src.utils',
        'src.workers',
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[
        # 排除不需要的模块
        'matplotlib',        # Phase 1 不需要
        'tkinter',
        'test',
        'unittest',
        'distutils',
        'setuptools',
    ],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

# PYZ 阶段
pyz = PYZ(
    a.pure,
    a.zipped_data,
    cipher=block_cipher
)

# EXE 阶段
exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='YOLOPlatform',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,                      # 不使用 UPX 压缩
    console=False,                  # 不显示控制台窗口
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=None,                      # 图标路径（如果有）
)

# COLLECT 阶段
coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=False,
    upx_exclude=[],
    name='YOLOPlatform'
)
