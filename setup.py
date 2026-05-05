from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="GrokOOD",                    # 包名
    version="0.1.0",                      # 版本号
    author="Wenjie Yang",                   # 作者
    author_email="wenjiey012@gmail.com",
    description="GrokOOD: A Benchmark for Out-of-Distribution Generalization in Remote Sensing Object Detection",  # 简短描述
    long_description=long_description,    # 从 README 读取详细描述
    long_description_content_type="text/markdown",
    url="https://github.com/blackantywj/GrokOOD",  # 项目地址
    packages=find_packages(where="src"),  # 自动发现 src 下的包
    package_dir={"": "src"},              # 告诉 setuptools 包在 src 下
    classifiers=[                         # 分类信息（可选但推荐）
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",              # Python 版本要求
    install_requires=[                     # 依赖包列表
        # "requests>=2.25.0",  # 示例：添加你的依赖
    ],
    extras_require={                       # 可选依赖（如开发工具）
        "dev": [
            "pytest>=6.0",
            "pytest-cov>=2.0",
        ],
    },
    entry_points={                         # 可选：定义命令行工具
        "console_scripts": [
            "my_command=GrokOOD.core:main",  # 命令名=包.模块:函数
        ],
    },
)