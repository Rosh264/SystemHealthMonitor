const cpuText = document.getElementById("cpu");
const memoryText = document.getElementById("memory");
const diskText = document.getElementById("disk");

const hostname = document.getElementById("hostname");
const user = document.getElementById("user");
const os = document.getElementById("os");
const python = document.getElementById("python");
const cpuCount = document.getElementById("cpu_count");
const uptime = document.getElementById("uptime");

const alertBox = document.getElementById("alertBox");

const labels = [];

const cpuData = [];
const memoryData = [];
const diskData = [];

function createChart(id, label, color) {

    return new Chart(document.getElementById(id), {

        type: "line",

        data: {

            labels: labels,

            datasets: [

                {

                    label: label,

                    data: [],

                    borderColor: color,

                    backgroundColor: color,

                    tension: 0.3,

                    fill: false

                }

            ]

        },

        options: {

            responsive: true,

            animation: false,

            scales: {

                y: {

                    min: 0,

                    max: 100

                }

            }

        }

    });

}

const cpuChart = createChart("cpuChart", "CPU %", "#ef4444");

const memoryChart = createChart("memoryChart", "Memory %", "#22c55e");

const diskChart = createChart("diskChart", "Disk %", "#3b82f6");

async function loadData() {

    const response = await fetch("/api/system-health");

    const data = await response.json();

    cpuText.innerHTML = "<b>" + data.cpu + "%</b>";

    memoryText.innerHTML = "<b>" + data.memory + "%</b>";

    diskText.innerHTML = "<b>" + data.disk + "%</b>";

    hostname.innerText = data.hostname;

    user.innerText = data.user;

    os.innerText = data.os;

    python.innerText = data.python;

    cpuCount.innerText = data.cpu_count;

    uptime.innerText = data.boot_time;

    if (data.alert == "") {

        alertBox.style.display = "none";

    }

    else {

        alertBox.style.display = "block";

        alertBox.innerHTML = data.alert;

    }

    const time = new Date().toLocaleTimeString();

    labels.push(time);

    cpuData.push(data.cpu);

    memoryData.push(data.memory);

    diskData.push(data.disk);

    if (labels.length > 15) {

        labels.shift();

        cpuData.shift();

        memoryData.shift();

        diskData.shift();

    }

    cpuChart.data.labels = labels;
    memoryChart.data.labels = labels;
    diskChart.data.labels = labels;

    cpuChart.data.datasets[0].data = cpuData;
    memoryChart.data.datasets[0].data = memoryData;
    diskChart.data.datasets[0].data = diskData;

    cpuChart.update();
    memoryChart.update();
    diskChart.update();

}

loadData();

setInterval(loadData,3000);