# 文档目录结构

## 顶层index.md
```md
---
# https://vitepress.dev/reference/default-theme-home-page
layout: home

hero:
  name: "qtprj"
  text: "qt6项目构建脚手架"
  tagline: 
  actions:
    - theme: brand
      text: 使用指南
      link: /guide/
    - theme: alt
      text:  开发文档说明
      link: /develop/

features:
  - title: 🚀
    details: 快速构建基于qt6+CMake的项目模板，支持QtWidget和QtQuick.
  - title: ⚙️配置强
    details: 可以根据需求自己指定自己工程模版
  - title: 📦
    details: 支持二次开发，修改适合自己的项目模板
---

```
## 子文档目录结构
```
develop
├── index.md
├── install.md
└── structure.md
guide
├── index.md
└── quick_start.md
index.md
```
::: tip 注意
注意每个目录下需要一个`index.md`文件，方便侧边栏自动生成，和路径美观
:::
## 手动配置侧边栏
修改`.vitepress/config.mts`如下：
```js
import{defineConfig} from 'vitepress'

    // https://vitepress.dev/reference/site-config
    export default defineConfig({
      title: "Python 项目构建工具",
      description: "Python 项目构建工具",
      themeConfig: {
        // https://vitepress.dev/reference/default-theme-config
        nav:
        [ {text: '主页', link: '/'}, {text: '开发文档', link: '/develop/'} ],

        sidebar: {
          "/guide/" : [ {
            text: '用户指南',
            items:
            [
              {text: '快速开始', link: '/guide/quick_start'},
            ]
          } ],

          "/develop/" : [ {
            text: '开发文档',
            items:
            [
              {text: '环境安装', link: '/develop/install'},
              {text: '项目目录结构', link: '/develop/structure'},
            ]
          } ]
        },

        socialLinks:
        [ {icon: 'github', link: 'https://github.com/archeno/qtprj'} ]
      }
    })
```
## 安装自动侧边栏插件
如果文档下文件较多，手动添加比较复杂，则可以安装插件`vitepress-sidebar`
```sh
npm i vitepress-sidebar -D
```
修改配置文件如下
```js(4)
...

import{generateSidebar} from 'vitepress-sidebar'

        sidebar:generateSidebar({
          documentRootPath: '.',  // 文档根目录
          scanStartPath: '.',     // 从哪里开始扫描
        }),
...
```
但是这种方式没有手动灵活，标题自动为文件目录名,且会生成所有文档的侧边栏（不会根据路径生成指定路径下的侧边栏）

