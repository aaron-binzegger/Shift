<script setup>
import { ref } from "vue";
import HrChart from "./hr_chart.vue";

const hr_data = ref(null); 
const training = ref(null);

async function laden () {
  const antwort = await fetch(`http://127.0.0.1:8000/hr/data/${training.value}`);
  const daten = await antwort.json();
  hr_data.value = daten.hr_data;
}

</script>

<template>
  <input v-model="training" >
  <button @click="laden">Anzeigen</button>
  <HrChart v-if="hr_data !== null":pulsvalue="hr_data" />
</template>
