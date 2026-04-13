import { defineConfig } from 'vite'
import tailwindcss from '@tailwindcss/vite'

import { resolve } from 'path'

export default defineConfig({
  plugins: [
    tailwindcss(),
  ],
  build: {
    rollupOptions: {
      input: {
        main: resolve(__dirname, 'index.html'),
        placeholder: resolve(__dirname, 'embed/case-placeholder.html'),
        case_web: resolve(__dirname, 'embed/case-web.html')
      }
    }
  }
})
