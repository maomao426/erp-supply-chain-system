<template>
  <el-card>
    <template #header>
      <span>AI经营建议</span>
    </template>

    <el-alert
      v-for="(item,index) in advice"
      :key="index"
      :title="item"
      type="info"
      :closable="false"
      style="margin-bottom:10px;"
    />

  </el-card>
</template>


<script setup lang="ts">

defineProps<{
  advice: string[]
}>()

</script>