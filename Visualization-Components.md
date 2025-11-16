# Visualization Components

Interactive chart and graph components for Aurora CloudBank Symbolic's Synergy Dashboard.

## 🌟 Overview

Visualization components include:
- **Time-series charts**: Line/area charts for metric trends
- **Network topology**: Force-directed graphs for component relationships
- **Heatmaps**: Synergy score matrices
- **Gauges**: Real-time health indicators
- **Bar charts**: Resource usage comparisons

```
┌──────────────────────────────────────────┐
│    Visualization Component Library        │
├──────────────────────────────────────────┤
│                                          │
│  1. Time-Series Line Chart               │
│     ┌────────────────────────┐          │
│     │  100% ┤     ╱─╲        │          │
│     │   75% ┤   ╱     ╲      │          │
│     │   50% ┤ ╱         ╲╱   │          │
│     │   25% ┤╱               │          │
│     │    0% └─────────────── │          │
│     └────────────────────────┘          │
│     Health Score Over Time              │
│                                          │
│  2. Network Topology Graph              │
│     ┌────────────────────────┐          │
│     │   ●────●                │          │
│     │   │    │                │          │
│     │   ●────●────●           │          │
│     │        │    │           │          │
│     │        ●────●           │          │
│     └────────────────────────┘          │
│     Component Relationships             │
│                                          │
│  3. Synergy Heatmap                     │
│     ┌────────────────────────┐          │
│     │ ■ ■ ■ ■ ■              │          │
│     │ ■ ■ ■ ■ ■              │          │
│     │ ■ ■ ■ ■ ■              │          │
│     └────────────────────────┘          │
│     Component Pair Scores               │
│                                          │
│  4. Health Gauge                        │
│     ┌────────────────────────┐          │
│     │      ╱─────╲            │          │
│     │     │  95%  │           │          │
│     │      ╲─────╱            │          │
│     └────────────────────────┘          │
│     Current Health Status               │
│                                          │
└──────────────────────────────────────────┘
```

## 📊 Time-Series Charts

### **Health Score Trend**

```javascript
// Chart.js configuration for health trends
const healthChartConfig = {
    type: 'line',
    data: {
        labels: timestamps,  // ['10:00', '10:05', '10:10', ...]
        datasets: [{
            label: 'Health Score',
            data: healthScores,  // [95.2, 94.8, 96.1, ...]
            borderColor: '#4ade80',
            backgroundColor: 'rgba(74, 222, 128, 0.1)',
            tension: 0.4
        }]
    },
    options: {
        responsive: true,
        scales: {
            y: {
                min: 0,
                max: 100,
                title: { display: true, text: 'Health (%)' }
            }
        }
    }
};

const healthChart = new Chart(ctx, healthChartConfig);
```

### **Resource Usage Chart**

```javascript
// Multi-line chart for CPU and memory
const resourceChartConfig = {
    type: 'line',
    data: {
        labels: timestamps,
        datasets: [
            {
                label: 'CPU %',
                data: cpuData,
                borderColor: '#f87171',
                yAxisID: 'y'
            },
            {
                label: 'Memory MB',
                data: memoryData,
                borderColor: '#60a5fa',
                yAxisID: 'y1'
            }
        ]
    },
    options: {
        scales: {
            y: { type: 'linear', position: 'left', title: { text: 'CPU %' } },
            y1: { type: 'linear', position: 'right', title: { text: 'Memory MB' } }
        }
    }
};
```

## 🗺️ Network Topology

### **Force-Directed Graph**

```javascript
// D3.js force simulation for component topology
const simulation = d3.forceSimulation(nodes)
    .force('link', d3.forceLink(links).id(d => d.id).distance(100))
    .force('charge', d3.forceManyBody().strength(-300))
    .force('center', d3.forceCenter(width / 2, height / 2));

// Draw nodes
const node = svg.selectAll('.node')
    .data(nodes)
    .enter().append('circle')
    .attr('class', 'node')
    .attr('r', d => 5 + d.health / 10)  // Size by health
    .attr('fill', d => getCategoryColor(d.category))
    .call(d3.drag()
        .on('start', dragStarted)
        .on('drag', dragged)
        .on('end', dragEnded));

// Draw links
const link = svg.selectAll('.link')
    .data(links)
    .enter().append('line')
    .attr('class', 'link')
    .attr('stroke-width', d => d.weight * 5)  // Thickness by weight
    .attr('stroke', '#999');

// Update positions on tick
simulation.on('tick', () => {
    link
        .attr('x1', d => d.source.x)
        .attr('y1', d => d.source.y)
        .attr('x2', d => d.target.x)
        .attr('y2', d => d.target.y);
    
    node
        .attr('cx', d => d.x)
        .attr('cy', d => d.y);
});
```

### **Static SVG Topology**

```javascript
// Simpler SVG rendering without force simulation
function renderTopology(topology) {
    const svg = document.getElementById('topology-svg');
    
    // Render nodes
    topology.nodes.forEach(node => {
        const circle = document.createElementNS('http://www.w3.org/2000/svg', 'circle');
        circle.setAttribute('cx', node.x);
        circle.setAttribute('cy', node.y);
        circle.setAttribute('r', 10 + node.health / 10);
        circle.setAttribute('fill', getCategoryColor(node.category));
        circle.setAttribute('data-id', node.id);
        svg.appendChild(circle);
    });
    
    // Render edges
    topology.edges.forEach(edge => {
        const line = document.createElementNS('http://www.w3.org/2000/svg', 'line');
        line.setAttribute('x1', edge.source.x);
        line.setAttribute('y1', edge.source.y);
        line.setAttribute('x2', edge.target.x);
        line.setAttribute('y2', edge.target.y);
        line.setAttribute('stroke', '#999');
        line.setAttribute('stroke-width', edge.weight * 3);
        svg.appendChild(line);
    });
}
```

## 🔥 Heatmaps

### **Synergy Score Matrix**

```javascript
// Heatmap using Plotly.js
const heatmapData = [{
    z: synergyMatrix,  // 2D array of scores
    x: componentNames,
    y: componentNames,
    type: 'heatmap',
    colorscale: [
        [0, '#ef4444'],    // Red (low synergy)
        [0.5, '#fbbf24'],  // Yellow (medium)
        [1, '#22c55e']     // Green (high synergy)
    ],
    hoverongaps: false
}];

const layout = {
    title: 'Component Synergy Scores',
    xaxis: { title: 'Component' },
    yaxis: { title: 'Component' }
};

Plotly.newPlot('heatmap', heatmapData, layout);
```

### **Resource Usage Heatmap**

```javascript
// Time-based resource heatmap
const resourceHeatmap = [{
    z: resourceData,  // 2D array: [component][time]
    x: timestamps,
    y: componentNames,
    type: 'heatmap',
    colorscale: 'YlOrRd',
    colorbar: { title: 'CPU %' }
}];
```

## 📈 Gauges & Indicators

### **Health Gauge**

```javascript
// Gauge chart for current health
const gaugeConfig = {
    type: 'doughnut',
    data: {
        datasets: [{
            data: [healthScore, 100 - healthScore],
            backgroundColor: [
                healthScore > 80 ? '#22c55e' : 
                healthScore > 50 ? '#fbbf24' : '#ef4444',
                '#e5e7eb'
            ],
            borderWidth: 0
        }]
    },
    options: {
        circumference: 180,
        rotation: 270,
        cutout: '75%',
        plugins: {
            legend: { display: false },
            tooltip: { enabled: false }
        }
    }
};

// Add center text
const centerText = {
    id: 'centerText',
    beforeDraw(chart) {
        const { ctx, chartArea: { width, height } } = chart;
        ctx.save();
        ctx.font = 'bold 32px sans-serif';
        ctx.fillStyle = '#000';
        ctx.textAlign = 'center';
        ctx.textBaseline = 'middle';
        ctx.fillText(`${healthScore}%`, width / 2, height / 2 + 20);
        ctx.restore();
    }
};
```

### **Status Indicators**

```javascript
// Simple status indicators
function createStatusBadge(status, count) {
    const colors = {
        active: '#22c55e',
        degraded: '#fbbf24',
        offline: '#ef4444'
    };
    
    return `
        <div class="status-badge" style="background-color: ${colors[status]}">
            <span class="status-label">${status}</span>
            <span class="status-count">${count}</span>
        </div>
    `;
}
```

## 📊 Bar Charts

### **Component Comparison**

```javascript
// Horizontal bar chart for resource comparison
const barChartConfig = {
    type: 'bar',
    data: {
        labels: componentNames,
        datasets: [{
            label: 'CPU Usage (%)',
            data: cpuUsageData,
            backgroundColor: '#60a5fa'
        }]
    },
    options: {
        indexAxis: 'y',
        scales: {
            x: {
                beginAtZero: true,
                max: 100,
                title: { display: true, text: 'CPU %' }
            }
        }
    }
};
```

### **Stacked Bar Chart**

```javascript
// Stacked bar for multiple metrics
const stackedBarConfig = {
    type: 'bar',
    data: {
        labels: componentNames,
        datasets: [
            {
                label: 'CPU',
                data: cpuData,
                backgroundColor: '#f87171'
            },
            {
                label: 'Memory',
                data: memoryData,
                backgroundColor: '#60a5fa'
            },
            {
                label: 'Network',
                data: networkData,
                backgroundColor: '#34d399'
            }
        ]
    },
    options: {
        scales: {
            x: { stacked: true },
            y: { stacked: true }
        }
    }
};
```

## 🎨 Styling & Theming

### **Color Schemes**

```css
:root {
    /* Category colors */
    --color-memory: #60a5fa;     /* Blue */
    --color-compute: #34d399;    /* Green */
    --color-privacy: #a78bfa;    /* Purple */
    --color-audit: #fbbf24;      /* Yellow */
    --color-governance: #f87171; /* Red */
    
    /* Status colors */
    --color-active: #22c55e;
    --color-degraded: #fbbf24;
    --color-offline: #ef4444;
    
    /* Chart colors */
    --chart-background: #ffffff;
    --chart-grid: #e5e7eb;
    --chart-text: #374151;
}
```

### **Responsive Design**

```css
.chart-container {
    position: relative;
    height: 400px;
    width: 100%;
}

@media (max-width: 768px) {
    .chart-container {
        height: 300px;
    }
}

canvas {
    max-width: 100%;
    height: auto !important;
}
```

## 🔄 Real-Time Updates

### **Chart Update Function**

```javascript
function updateChart(chart, newData) {
    // Add new data point
    chart.data.labels.push(newData.timestamp);
    chart.data.datasets[0].data.push(newData.value);
    
    // Remove old data (keep last 50 points)
    if (chart.data.labels.length > 50) {
        chart.data.labels.shift();
        chart.data.datasets[0].data.shift();
    }
    
    // Animate update
    chart.update('active');
}

// WebSocket handler
ws.onmessage = (event) => {
    const update = JSON.parse(event.data);
    updateChart(healthChart, update);
};
```

## 📚 Related Pages

- [[Dashboard-Overview]] - Dashboard introduction
- [[Real-Time-Metrics]] - Metrics collection
- [[Dashboard-API]] - REST API reference
