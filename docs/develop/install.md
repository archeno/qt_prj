# python 标准工程创建

## 安装pipx
* pipx 会在独立环境中安装可执行 Python 工具
* 直接可以在命令行使用你的 CLI（如 myproj）
* 保持环境隔离，同时全局可用
* 很适合脚手架、CLI 工具类型的项目 
```sh
pip install --user pipx
```

## 安装 hatch
**`hatch`** 是Python 项目脚手架，用于生成标准的项目目录结构

```sh
pipx install hatch
```
> 使用`pipx`可以将安装的程序放在独立的虚拟环境中，并且全局可用，
> 适用于安装命令行工具

## 创建标准python项目
```sh
hatch new qtprj
```
生成目录结构如下：
```
qtprj
├── src
│   └── qtprj
│       ├── __about__.py
│       └── __init__.py
├── tests
│   └── __init__.py
├── LICENSE.txt
├── README.md
└── pyproject.toml
```
## 初始化vitepress文档项目
### 安装依赖
在项目录下创建docs目录，进入文件夹执行
```sh
npm add -D vitepress@next
```
### 初始化项目配置
```sh
npx vitepress init
```


