(function () {
  'use strict';

  let started = false;
  let generatedUrl = null;

  async function generate() {
    if (started) return;
    started = true;
    const fallback = document.getElementById('download-fallback');
    const spinner = document.getElementById('download-spinner');
    const status = document.getElementById('download-status');
    const errorText = document.getElementById('download-error');
    fallback.hidden = true;
    spinner.hidden = false;
    status.textContent = 'Preparing Your Performance Report';

    try {
      if (!window.LakshyaReport) throw new Error('The PDF report module was not loaded.');
      const store = JSON.parse(localStorage.getItem('ibps_mocktest_v1') || '{}');
      const hasCompleted = Object.values(store).some((state) =>
        state && typeof state === 'object' &&
        state.status === 'submitted' &&
        (state.percentage !== undefined || state.score !== undefined)
      );
      if (!hasCompleted) {
        status.textContent = 'NO PERFORMANCE RECORD FOUND';
        spinner.hidden = true;
        errorText.textContent = 'You have not completed any examination or practice paper yet.';
        fallback.hidden = false;
        const retry = document.getElementById('retry-download');
        if (retry) retry.hidden = true;
        const manual = document.getElementById('manual-download');
        if (manual) manual.hidden = true;
        window.setTimeout(() => window.location.replace('index.html'), 5000);
        return;
      }
      const papers = await fetch('data/papers.json').then((response) => {
        if (!response.ok) throw new Error(`Could not load the paper registry (HTTP ${response.status}).`);
        return response.json();
      });
      await window.LakshyaReport.downloadCumulative(papers);
      status.textContent = 'Your Performance Report Is Ready';
      spinner.hidden = true;
      window.setTimeout(() => window.location.replace('index.html'), 650);
    } catch (error) {
      started = false;
      spinner.hidden = true;
      status.textContent = 'Report Generation Could Not Be Completed';
      errorText.textContent = error instanceof Error ? error.message : 'An unknown PDF generation error occurred.';
      fallback.hidden = false;
      console.error('Lakshya PDF report generation failed:', error);
    }
  }

  document.getElementById('retry-download').addEventListener('click', generate);
  document.getElementById('manual-download').addEventListener('click', generate);
  window.addEventListener('beforeunload', () => {
    if (generatedUrl) URL.revokeObjectURL(generatedUrl);
  });
  document.addEventListener('DOMContentLoaded', generate);
})();
