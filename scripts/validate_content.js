/**
 * Content Validation Script for SSB Practice Website Datasets
 * Checks for:
 * - Duplicate IDs across datasets
 * - Missing required fields (id, question/title/text)
 * - MCQ options and correct answer index bounds (for MCQ files)
 * - SSB qualitative workspace file integrity
 */

const fs = require('fs');
const path = require('path');

const DATA_DIR = path.join(__dirname, '../data/ssb');

function validateDatasets() {
  if (!fs.existsSync(DATA_DIR)) {
    console.error(`Data directory not found: ${DATA_DIR}`);
    process.exit(1);
  }

  const files = fs.readdirSync(DATA_DIR).filter(f => f.endsWith('.json'));
  let totalErrors = 0;
  let totalWarnings = 0;
  let totalItemsChecked = 0;
  const globalIds = new Set();

  console.log(`Starting validation for ${files.length} JSON dataset files in ${DATA_DIR}...\n`);

  files.forEach(file => {
    const filepath = path.join(DATA_DIR, file);
    let raw;
    try {
      raw = fs.readFileSync(filepath, 'utf8');
    } catch (err) {
      console.error(`[ERROR] Failed to read file ${file}: ${err.message}`);
      totalErrors++;
      return;
    }

    let data;
    try {
      data = JSON.parse(raw);
    } catch (err) {
      console.error(`[ERROR] Invalid JSON format in ${file}: ${err.message}`);
      totalErrors++;
      return;
    }

    // Extract items based on structure
    const items = data.questions || data.entries || data.topics || data.exercises || data.words || data.situations || data.images || (Array.isArray(data) ? data : null);
    if (!items || !Array.isArray(items)) {
      console.warn(`[WARNING] File ${file} does not contain standard iterable items.`);
      totalWarnings++;
      return;
    }

    items.forEach((item, index) => {
      totalItemsChecked++;
      const itemId = item.id || `file_${file}_index_${index}`;

      // Check duplicate IDs
      if (item.id) {
        if (globalIds.has(item.id)) {
          console.error(`[ERROR] Duplicate ID found: '${item.id}' in ${file} at index ${index}`);
          totalErrors++;
        } else {
          globalIds.add(item.id);
        }
      } else {
        console.warn(`[WARNING] Missing 'id' field in ${file} at index ${index}`);
        totalWarnings++;
      }

      // If it's an MCQ question (has options)
      if (item.options !== undefined || item.correctAnswerIndex !== undefined) {
        if (!Array.isArray(item.options) || item.options.length < 2) {
          console.error(`[ERROR] Insufficient or missing options in ${file}, ID: ${itemId}`);
          totalErrors++;
        }
        if (item.correctAnswerIndex === undefined || typeof item.correctAnswerIndex !== 'number' || item.correctAnswerIndex < 0 || item.correctAnswerIndex >= (item.options ? item.options.length : 4)) {
          console.error(`[ERROR] Invalid or out-of-bounds correctAnswerIndex in ${file}, ID: ${itemId}`);
          totalErrors++;
        }
      }

      // Check text presence
      const textContent = item.question || item.title || item.word || item.situation || item.description || item.name;
      if (!textContent || typeof textContent !== 'string' || textContent.trim() === '') {
        console.error(`[ERROR] Empty or missing text content in ${file}, ID: ${itemId}`);
        totalErrors++;
      }
    });

    console.log(`[PASS] Validated ${file}: ${items.length} items checked.`);
  });

  console.log(`\n========================================`);
  console.log(`VALIDATION COMPLETE`);
  console.log(`========================================`);
  console.log(`Total Files Checked: ${files.length}`);
  console.log(`Total Items Verified: ${totalItemsChecked}`);
  console.log(`Total Errors Found: ${totalErrors}`);
  console.log(`Total Warnings: ${totalWarnings}`);
  console.log(`========================================\n`);

  if (totalErrors > 0) {
    console.error(`Validation failed with ${totalErrors} errors.`);
    process.exit(1);
  } else {
    console.log(`All datasets successfully validated with 0 errors!`);
  }
}

validateDatasets();
