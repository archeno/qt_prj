import{defineConfig} from 'vitepress';
import{generateSidebar} from 'vitepress-sidebar'

    // https://vitepress.dev/reference/site-config
    export default defineConfig({
      title: "Python 项目构建工具",
      description: "Python 项目构建工具",
      themeConfig: {
        // https://vitepress.dev/reference/default-theme-config
        nav:
        [ {text: '主页', link: '/'}, {text: '开发文档', link: '/develop/'} ],

        sidebar:generateSidebar({
          documentRootPath: '.',  // 文档根目录
          scanStartPath: '.',     // 从哪里开始扫描
        }),

        socialLinks:
        [ {icon: 'github', link: 'https://github.com/archeno/qtprj'} ]
      }
    })
