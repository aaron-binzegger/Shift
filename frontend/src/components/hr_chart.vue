<script setup>
    import { Line } from 'vue-chartjs'
    import { computed } from "vue"
    import { Chart as ChartJS, LineElement, PointElement, CategoryScale, LinearScale, Title, Tooltip, Legend } from 'chart.js'

    ChartJS.register(LineElement, PointElement, CategoryScale, LinearScale, Title, Tooltip, Legend)

    const props = defineProps({ pulsvalue: Array });

    const chartData = computed(() => ({
        labels: props.pulsvalue.map((wert, index) => index),
        datasets: [
            {
                label: "Herzfrequenz",
                data: props.pulsvalue,
                borderColor: "steelblue"
            }
        ]
    }));

    const chartOptions = {
        responsive: true,
        elements: { point: {radius: 0} },
        scales: {
            x: { title: { display: true, text: "Zeit(s)"} },
            y: { title: { display: true, text: "Herzfrequenz"}}
        }
    };
    
</script>

<template>
   <Line :data="chartData" :options="chartOptions" />
</template>