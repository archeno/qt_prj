import{defineConfig} from 'vitepress'

    // https://vitepress.dev/reference/site-config
    export default defineConfig({
      title: "Python 项目构建工具",
      description: "Python 项目构建工具",
      themeConfig: {
        // https://vitepress.dev/reference/default-theme-config
        nav:
        [
          {text: '主页', link: '/'}, {text: "使用指南", link: '/guide/'},
          {text: '开发文档', link: '/develop/'}
        ],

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
