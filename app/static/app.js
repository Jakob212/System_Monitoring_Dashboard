async function fetchMetrics() {
  try {
    const res = await fetch("/api/metrics");
    const data = await res.json();
    updateDashboard(data);
  } catch (err) {
    console.error("Failed to fetch metrics:", err);
  }
}

function formatUptime(seconds) {
  const days = Math.floor(seconds / 86400);
  seconds %= 86400;
  const hours = Math.floor(seconds / 3600);
  seconds %= 3600;
  const minutes = Math.floor(seconds / 60);
  seconds = seconds % 60;

  const parts = [];
  if (days) parts.push(`${days}d`);
  if (hours) parts.push(`${hours}h`);
  if (minutes) parts.push(`${minutes}m`);
  parts.push(`${seconds}s`);
  return parts.join(" ");
}

function updateSection(metrics, prefix) {
  if (!metrics) {
    if (prefix === "lin") {
      setLinuxStatus(false);
    }
    return;
  }

  if (prefix === "lin") {
    setLinuxStatus(true);
  }

  document.getElementById(`cpuPercent-${prefix}`).innerText =
    metrics.cpu_percent.toFixed(1);
  document.getElementById(`cpuCores-${prefix}`).innerText =
    metrics.cpu_count_logical;

  document.getElementById(`memPercent-${prefix}`).innerText =
    metrics.memory_percent.toFixed(1);
  document.getElementById(`memUsed-${prefix}`).innerText =
    metrics.memory_used_mb.toFixed(1);
  document.getElementById(`memTotal-${prefix}`).innerText =
    metrics.memory_total_mb.toFixed(1);

  document.getElementById(`diskPercent-${prefix}`).innerText =
    metrics.disk_percent.toFixed(1);
  document.getElementById(`diskUsed-${prefix}`).innerText =
    metrics.disk_used_gb.toFixed(2);
  document.getElementById(`diskTotal-${prefix}`).innerText =
    metrics.disk_total_gb.toFixed(2);

  document.getElementById(`netSent-${prefix}`).innerText =
    metrics.net_bytes_sent_mb.toFixed(2);
  document.getElementById(`netRecv-${prefix}`).innerText =
    metrics.net_bytes_recv_mb.toFixed(2);

  document.getElementById(`uptime-${prefix}`).innerText = formatUptime(
    metrics.uptime_seconds
  );
  document.getElementById(
    `platform-${prefix}`
  ).innerText = `${metrics.platform} ${metrics.platform_release}`;

  const tbody = document.getElementById(`processTableBody-${prefix}`);
  tbody.innerHTML = "";
  (metrics.top_processes || []).forEach((p) => {
    const tr = document.createElement("tr");
    tr.innerHTML = `
      <td>${p.pid}</td>
      <td>${p.name}</td>
      <td>${p.cpu_percent.toFixed(1)}</td>
      <td>${p.memory_percent.toFixed(1)}</td>
    `;
    tbody.appendChild(tr);
  });
}

function setLinuxStatus(isOnline) {
  const badge = document.getElementById("linux-status");
  if (!badge) return;
  if (isOnline) {
    badge.textContent = "online";
    badge.classList.remove("status-offline");
    badge.classList.add("status-online");
  } else {
    badge.textContent = "offline";
    badge.classList.remove("status-online");
    badge.classList.add("status-offline");
  }
}

function updateDashboard(data) {
  if (!data) return;

  if (data.windows) {
    updateSection(data.windows, "win");
  }

  if (Object.prototype.hasOwnProperty.call(data, "linux")) {
    updateSection(data.linux, "lin");
  } else {
    setLinuxStatus(false);
  }
}

fetchMetrics();
setInterval(fetchMetrics, 2000);
