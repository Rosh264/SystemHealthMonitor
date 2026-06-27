async function loadData(){

    const response = await fetch("/api/system-health");

    const data = await response.json();

    document.getElementById("cpu").innerHTML = data.cpu + "%";

    document.getElementById("memory").innerHTML = data.memory + "%";

    document.getElementById("disk").innerHTML = data.disk + "%";

    document.getElementById("cpuBar").value = data.cpu;

    document.getElementById("memoryBar").value = data.memory;

    document.getElementById("diskBar").value = data.disk;

    document.getElementById("time").innerHTML =
        "Last Updated : " + new Date().toLocaleTimeString();

    document.getElementById("alertBox").innerHTML = data.alert;

}

loadData();

setInterval(loadData,3000);