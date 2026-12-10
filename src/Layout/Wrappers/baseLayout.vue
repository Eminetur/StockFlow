<template>
  <div class="app-container app-theme-white">
    <Header />
    <SidebarNav />

    <div class="app-main__outer">
      <div class="app-main__inner">
        <slot></slot>
      </div>

      <StockFlowFooter />
    </div>
  </div>
</template>

<script>
import { defineComponent } from 'vue'
import Header from '../Components/Header.vue'
import SidebarNav from '../../components/SidebarNav.vue'
import StockFlowFooter from '../../components/StockFlowFooter.vue'

export default defineComponent({
  name: 'BaseLayout',
  components: {
    Header,
    SidebarNav,
    StockFlowFooter
  }
})
</script>
