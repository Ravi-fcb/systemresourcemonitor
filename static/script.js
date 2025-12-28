let cpuChart, memChart, diskChart, netChart;
let labels = [];
let cpuData = [], memData = [], diskReadData = [], diskWriteData = [], netSentData = [], netRecvData = [];

function createChart(ctx, colors, datasets) {
  return new Chart(ctx, {
    type: 'line',
    data: {
      labels,
      datasets: datasets.map((ds, i) => ({
        label: ds.label,
        borderColor: colors[i],
        backgroundColor: colors[i] + '33',
        data: ds.data,
        fill: true,
        tension: 0.4,
        borderWidth: 2,
        pointRadius: 0
      }))
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      scales: {
        x: { ticks: { display: false }, grid: { display: false } },
        y: { beginAtZero: true, grid: { color: '#eee' } }
      },
      plugins: {
        legend: { position: 'bottom', labels: { boxWidth: 10 } },
      }
    }
  });
}

function setupCharts() {
  cpuChart = createChart(
    document.getElementById('cpuChart'),
    ['#e74c3c'],
    [{ label: 'CPU %', data: cpuData }]
  );

  memChart = createChart(
    document.getElementById('memChart'),
    ['#007bff'],
    [{ label: 'Memory %', data: memData }]
  );

  diskChart = createChart(
    document.getElementById('diskChart'),
    ['#27ae60', '#f39c12'],
    [
      { label: 'Disk Read (B)', data: diskReadData },
      { label: 'Disk Write (B)', data: diskWriteData }
    ]
  );

  netChart = createChart(
    document.getElementById('netChart'),
    ['#8e44ad', '#2ecc71'],
    [
      { label: 'Sent (B)', data: netSentData },
      { label: 'Received (B)', data: netRecvData }
    ]
  );

  updateCharts();
}

function updateCharts() {
  fetch('/api/latest')
    .then(res => res.json())
    .then(data => {
      if (!data.timestamp) return;

      labels.push(data.timestamp);
      cpuData.push(data.cpu);
      memData.push(data.memory);
      diskReadData.push(data.disk_read);
      diskWriteData.push(data.disk_write);
      netSentData.push(data.net_sent);
      netRecvData.push(data.net_recv);

      if (labels.length > 60) {
        labels.shift(); cpuData.shift(); memData.shift();
        diskReadData.shift(); diskWriteData.shift();
        netSentData.shift(); netRecvData.shift();
      }

      cpuChart.update();
      memChart.update();
      diskChart.update();
      netChart.update();
    })
    .catch(() => console.log('Waiting for data...'));

  setTimeout(updateCharts, 1000);
}

function downloadLog() {
  window.location.href = '/download/log';
}
