/* Shared Sectional & Overall Qualification Evaluator
 * Works in both browser (window.QualificationEvaluator) and Node (module.exports).
 * Calculates gaps using full precision and rounds only for display.
 */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) {
    module.exports = factory();
  } else {
    root.QualificationEvaluator = factory();
  }
})(typeof globalThis !== 'undefined' ? globalThis : this, function () {
  'use strict';

  const STATUS = {
    CLEARED: 'CLEARED',
    NOT_CLEARED: 'NOT CLEARED',
    NOT_APPLICABLE: 'NOT APPLICABLE',
    NOT_VERIFIED: 'NOT VERIFIED',
    INSUFFICIENT_DATA: 'INSUFFICIENT DATA',
    NOT_DIRECTLY_COMPARABLE: 'NOT DIRECTLY COMPARABLE',
  };

  function norm(value) {
    return String(value || '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
  }

  function roundDisplay(value) {
    if (value === null || value === undefined || Number.isNaN(Number(value))) return null;
    return Math.round(Number(value) * 100) / 100;
  }

  function calcGap(obtained, required) {
    if (required === null || required === undefined || obtained === null || obtained === undefined) {
      return { gap: null, additionalMarksRequired: null };
    }
    const g = Number(obtained) - Number(required);
    return {
      gap: g,
      additionalMarksRequired: Math.max(0, Number(required) - Number(obtained)),
    };
  }

  function normalizeCategory(category) {
    const raw = String(category || 'General/UR').trim();
    const lc = raw.toLowerCase();
    if (lc === 'ur' || lc === 'gen' || lc === 'general' || lc === 'general/ur') return 'General/UR';
    if (lc === 'ews') return 'EWS';
    if (lc.startsWith('obc')) return 'OBC-NCL';
    if (lc === 'sc') return 'SC';
    if (lc === 'st') return 'ST';
    if (lc.includes('pw')) return 'PwBD';
    if (lc.includes('ex')) return 'Ex-servicemen';
    return raw;
  }

  function resolveExamKey(input, rulesData) {
    const exams = (rulesData && rulesData.exams) || {};
    const directId = String(input.examId || '').toLowerCase().trim();
    if (directId && exams[directId]) return directId;

    const haystacks = [
      input.examId,
      input.paperId,
      input.paperMeta && input.paperMeta.subject,
      input.paperMeta && input.paperMeta.exam,
      input.paperMeta && input.paperMeta.title,
    ].map(norm).filter(Boolean);

    const combined = haystacks.join(' | ');

    // Strict separation: never let Navik/Yantrik match CGCAT Assistant Commandant
    if (combined.includes('navik gd')) return 'icg-navik-gd';
    if (combined.includes('navik db')) return 'icg-navik-db';
    if (combined.includes('yantrik')) return 'icg-yantrik';
    if (combined.includes('cgcat') || combined.includes('assistant commandant')) return 'cgcat-ac';

    for (const [key, rule] of Object.entries(exams)) {
      if (rule.excludeAliases && rule.excludeAliases.some((ex) => combined.includes(norm(ex)))) continue;
      if (rule.aliases && rule.aliases.some((alias) => {
        const na = norm(alias);
        if (!na) return false;
        const re = new RegExp(`(?:^|\\s|\\|)${na.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}(?:$|\\s|\\|)`);
        return re.test(combined);
      })) {
        return key;
      }
    }
    return null;
  }

  function findBenchmark(examKey, stage, benchmarks) {
    if (!Array.isArray(benchmarks) || !examKey) return null;
    const normStage = norm(stage);
    const exact = benchmarks.find((b) =>
      norm(b.examinationId) === norm(examKey) &&
      b.recordType === 'OFFICIAL_NUMERICAL_BENCHMARK' &&
      b.officialCutoffs &&
      (!normStage || norm(b.stage).includes(normStage))
    ) || benchmarks.find((b) =>
      norm(b.examinationId) === norm(examKey) && (!normStage || norm(b.stage).includes(normStage))
    );
    return exact || benchmarks.find((b) => norm(b.examinationId) === norm(examKey)) || null;
  }

  function getVerifiedNumeric(obj, category) {
    if (!obj || typeof obj !== 'object') return null;
    const v = obj[category];
    return typeof v === 'number' && !Number.isNaN(v) ? v : null;
  }

  function isShortPracticeOrSingleSubject(input, rule, examKey) {
    const overallMax = Number(input.overallMax || 0);
    const sections = Array.isArray(input.sections) ? input.sections : [];
    const titleNorm = norm([
      input.paperId,
      input.paperMeta && input.paperMeta.title,
      input.paperMeta && input.paperMeta.subtitle,
    ].join(' '));

    if (titleNorm.includes('practice') && overallMax > 0 && overallMax <= 50) return true;
    if (titleNorm.includes('quiz') || titleNorm.includes('drill') || titleNorm.includes('workbook')) return true;

    if (examKey === 'cds') {
      if (sections.length === 1 && overallMax > 0 && overallMax <= 100) return true;
      if (overallMax > 0 && overallMax < 200) return true;
    }
    if (examKey === 'up-police-si') {
      if (overallMax > 0 && overallMax !== 400) return true;
    }
    return false;
  }

  function evaluateQualification(input, rulesData) {
    const safeInput = input || {};
    const category = normalizeCategory(safeInput.category || (rulesData && rulesData.defaultCategory));
    const sections = Array.isArray(safeInput.sections) ? safeInput.sections : [];
    const overallObtained = safeInput.overallObtained !== undefined && safeInput.overallObtained !== null
      ? Number(safeInput.overallObtained)
      : sections.reduce((sum, s) => sum + Number(s.obtained || 0), 0);
    const overallMax = safeInput.overallMax !== undefined && safeInput.overallMax !== null
      ? Number(safeInput.overallMax)
      : sections.reduce((sum, s) => sum + Number(s.maximum || 0), 0);

    const examKey = resolveExamKey(safeInput, rulesData);
    const baseRule = examKey && rulesData && rulesData.exams ? rulesData.exams[examKey] : null;
    const stageOverride = baseRule && baseRule.stageOverrides && safeInput.stage
      ? baseRule.stageOverrides[safeInput.stage]
      : null;
    const rule = baseRule ? { ...baseRule, ...(stageOverride || {}) } : null;
    const benchmark = findBenchmark(examKey, safeInput.stage, safeInput.benchmarks);

    const warnings = [];
    if (!safeInput.category) {
      warnings.push('No saved category preference found; displaying General/UR as reference.');
    }

    if (!rule) {
      return {
        examKey: null,
        examName: (safeInput.paperMeta && (safeInput.paperMeta.exam || safeInput.paperMeta.title)) || 'Practice Paper',
        category,
        stage: safeInput.stage || null,
        benchmarkYear: null,
        sourceRef: null,
        verificationStatus: STATUS.NOT_VERIFIED,
        isComparable: false,
        sectionalMinStatus: STATUS.NOT_VERIFIED,
        sectionalCutoffStatus: STATUS.NOT_VERIFIED,
        overallMinStatus: STATUS.NOT_VERIFIED,
        overallCutoffStatus: STATUS.NOT_VERIFIED,
        sections: sections.map((s) => ({
          name: s.name,
          obtained: Number(s.obtained || 0),
          maximum: Number(s.maximum || 0),
          minRequired: null,
          historicalCutoff: null,
          gap: null,
          additionalMarksRequired: null,
          status: STATUS.NOT_VERIFIED,
        })),
        overall: {
          obtained: overallObtained,
          maximum: overallMax,
          minRequired: null,
          historicalCutoff: null,
          gap: null,
          additionalMarksRequired: null,
          status: STATUS.NOT_VERIFIED,
        },
        finalStatus: STATUS.NOT_VERIFIED,
        finalVerdict: 'No verified qualification rule mapped for this paper. Mock score is for practice reference only.',
        warnings,
      };
    }

    // Score-scale incompatibility guards
    if (rule.scoreType === 'T_SCORE') {
      return buildNonComparable(rule, examKey, category, safeInput, sections, overallObtained, overallMax, benchmark, warnings,
        'CBAT requires a minimum T-score of 42 in each test battery. Standard MCQ mock scores are NOT DIRECTLY COMPARABLE to T-scores.');
    }
    if (rule.scoreType === 'NORMALIZED_OFFICIAL') {
      warnings.push('Official IMD 2022 final cutoffs are normalised scores. Raw mock scores cannot be directly compared to normalised cutoffs.');
      const sectionOut = sections.map((s) => ({
        name: s.name,
        obtained: Number(s.obtained || 0),
        maximum: Number(s.maximum || 0),
        minRequired: null,
        historicalCutoff: null,
        gap: null,
        additionalMarksRequired: null,
        status: STATUS.NOT_VERIFIED,
      }));
      return {
        examKey,
        examName: rule.name,
        category,
        stage: safeInput.stage || 'IMD 2022',
        benchmarkYear: 2022,
        sourceRef: rule.sourceRef,
        verificationStatus: rule.verificationStatus,
        isComparable: false,
        sectionalMinStatus: STATUS.NOT_VERIFIED,
        sectionalCutoffStatus: STATUS.NOT_VERIFIED,
        overallMinStatus: STATUS.NOT_DIRECTLY_COMPARABLE,
        overallCutoffStatus: STATUS.NOT_DIRECTLY_COMPARABLE,
        sections: sectionOut,
        overall: {
          obtained: overallObtained,
          maximum: overallMax,
          minRequired: null,
          historicalCutoff: null,
          gap: null,
          additionalMarksRequired: null,
          status: STATUS.NOT_DIRECTLY_COMPARABLE,
        },
        finalStatus: STATUS.NOT_DIRECTLY_COMPARABLE,
        finalVerdict: 'Raw practice score is NOT DIRECTLY COMPARABLE to normalised official IMD final cutoffs. Individual technical vs general aptitude cutoffs are NOT VERIFIED.',
        warnings,
      };
    }
    if (safeInput.isGateScore1000) {
      return buildNonComparable(rule, examKey, category, safeInput, sections, overallObtained, overallMax, benchmark, warnings,
        'GATE raw marks cannot be compared against 1000-point GATE scores.');
    }
    if (isShortPracticeOrSingleSubject(safeInput, rule, examKey)) {
      if (examKey === 'cds' && sections.length === 1 && overallMax === 100) {
        // Evaluate single CDS subject against its 20/100 sectional rule, NEVER issue combined verdict
        const s = sections[0];
        const req = 20;
        const { gap, additionalMarksRequired } = calcGap(s.obtained, req);
        const st = Number(s.obtained) >= req ? STATUS.CLEARED : STATUS.NOT_CLEARED;
        warnings.push('Single-subject CDS paper: combined academy-wise cutoff verdict requires all applicable papers (IMA/INA/AFA: 300, OTA: 200).');
        return {
          examKey,
          examName: rule.name,
          category,
          stage: safeInput.stage || 'Single Subject',
          benchmarkYear: safeInput.cycle || (benchmark && benchmark.year) || null,
          sourceRef: rule.sourceRef,
          verificationStatus: rule.verificationStatus,
          isComparable: true,
          sectionalMinStatus: st,
          sectionalCutoffStatus: STATUS.NOT_VERIFIED,
          overallMinStatus: STATUS.INSUFFICIENT_DATA,
          overallCutoffStatus: STATUS.INSUFFICIENT_DATA,
          sections: [{
            name: s.name,
            obtained: Number(s.obtained),
            maximum: Number(s.maximum),
            minRequired: req,
            historicalCutoff: null,
            gap,
            additionalMarksRequired,
            status: st,
          }],
          overall: {
            obtained: overallObtained,
            maximum: overallMax,
            minRequired: null,
            historicalCutoff: null,
            gap: null,
            additionalMarksRequired: null,
            status: STATUS.INSUFFICIENT_DATA,
          },
          finalStatus: st === STATUS.NOT_CLEARED ? STATUS.NOT_CLEARED : STATUS.INSUFFICIENT_DATA,
          finalVerdict: st === STATUS.NOT_CLEARED
            ? `Sectional minimum NOT CLEARED (${roundDisplay(s.obtained)}/${req}). Combined CDS academy verdict requires all applicable subjects.`
            : `Subject minimum CLEARED (${roundDisplay(s.obtained)}/${req}). Combined CDS academy verdict is INSUFFICIENT DATA from a single subject attempt.`,
          warnings,
        };
      }
      return buildNonComparable(rule, examKey, category, safeInput, sections, overallObtained, overallMax, benchmark, warnings,
        'Short practice test or single-subject quiz is NOT DIRECTLY COMPARABLE to full-length official examination cutoffs.');
    }

    // Standard evaluation
    const sectionResults = [];
    let anySecFail = false;
    let anySecUnknown = false;
    let anySecApplicable = false;

    sections.forEach((s) => {
      const sObt = Number(s.obtained || 0);
      const sMax = Number(s.maximum || 0);
      const sNorm = norm(s.name);

      if (rule.sectionalPolicy === 'NONE') {
        sectionResults.push({
          name: s.name, obtained: sObt, maximum: sMax,
          minRequired: null, historicalCutoff: null,
          gap: null, additionalMarksRequired: null,
          status: STATUS.NOT_APPLICABLE,
        });
        return;
      }

      if (rule.sectionalPolicy === 'FIXED_PERCENT' && typeof rule.sectionalMinPercent === 'number') {
        anySecApplicable = true;
        const req = (sMax * rule.sectionalMinPercent) / 100;
        const { gap, additionalMarksRequired } = calcGap(sObt, req);
        const st = sObt >= req ? STATUS.CLEARED : STATUS.NOT_CLEARED;
        if (st === STATUS.NOT_CLEARED) anySecFail = true;
        sectionResults.push({
          name: s.name, obtained: sObt, maximum: sMax,
          minRequired: req, historicalCutoff: null,
          gap, additionalMarksRequired, status: st,
        });
        return;
      }

      if (rule.sectionalPolicy === 'FIXED_MARKS' || rule.sectionalPolicy === 'FIXED_MARKS_BY_CATEGORY') {
        const matchedRule = (rule.sectionalRules || []).find((sr) =>
          sr.match.some((m) => {
            const nm = norm(m).replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
            return new RegExp(`(?:^|\\s)${nm}(?:$|\\s)`).test(sNorm);
          })
        );
        if (matchedRule) {
          anySecApplicable = true;
          let req = null;
          if (typeof matchedRule.minMarks === 'number') {
            req = sMax === matchedRule.maxMarks ? matchedRule.minMarks : (sMax * matchedRule.minPercent) / 100;
          } else if (matchedRule.minMarksByCategory) {
            req = matchedRule.minMarksByCategory[category] ?? matchedRule.minMarksByCategory['General/UR'] ?? null;
          }
          if (req === null) {
            anySecUnknown = true;
            sectionResults.push({ name: s.name, obtained: sObt, maximum: sMax, minRequired: null, historicalCutoff: null, gap: null, additionalMarksRequired: null, status: STATUS.NOT_VERIFIED });
          } else {
            const { gap, additionalMarksRequired } = calcGap(sObt, req);
            const st = sObt >= req ? STATUS.CLEARED : STATUS.NOT_CLEARED;
            if (st === STATUS.NOT_CLEARED) anySecFail = true;
            sectionResults.push({ name: s.name, obtained: sObt, maximum: sMax, minRequired: req, historicalCutoff: null, gap, additionalMarksRequired, status: st });
          }
          return;
        }
        anySecUnknown = true;
        sectionResults.push({ name: s.name, obtained: sObt, maximum: sMax, minRequired: null, historicalCutoff: null, gap: null, additionalMarksRequired: null, status: STATUS.NOT_VERIFIED });
        return;
      }

      if (rule.sectionalPolicy === 'CSAT_QUALIFYING') {
        if (sNorm.includes('csat') || sNorm.includes('paper ii') || sNorm.includes('paper 2')) {
          anySecApplicable = true;
          const req = sMax === 200 ? 66 : (sMax * 33) / 100;
          const { gap, additionalMarksRequired } = calcGap(sObt, req);
          const st = sObt >= req ? STATUS.CLEARED : STATUS.NOT_CLEARED;
          if (st === STATUS.NOT_CLEARED) anySecFail = true;
          sectionResults.push({ name: s.name, obtained: sObt, maximum: sMax, minRequired: req, historicalCutoff: null, gap, additionalMarksRequired, status: st });
        } else {
          // GS-I is evaluated for overall cutoff, NOT CSAT qualifying
          const gsCutoff = getVerifiedNumeric(safeInput.historicalCutoffByCategory, category)
            ?? getVerifiedNumeric(benchmark && benchmark.officialCutoffs, category);
          const { gap, additionalMarksRequired } = calcGap(sObt, gsCutoff);
          const st = gsCutoff === null ? STATUS.NOT_VERIFIED : (sObt >= gsCutoff ? STATUS.CLEARED : STATUS.NOT_CLEARED);
          if (gsCutoff === null) anySecUnknown = true;
          sectionResults.push({ name: s.name, obtained: sObt, maximum: sMax, minRequired: null, historicalCutoff: gsCutoff, gap, additionalMarksRequired, status: st });
        }
        return;
      }

      if (rule.sectionalPolicy === 'CAPF_PAPER_II_MIN') {
        if (sNorm.includes('paper ii') || sNorm.includes('paper 2')) {
          anySecApplicable = true;
          const req = (rule.paperIIMinMarksByCategory && rule.paperIIMinMarksByCategory[category]) ?? 50;
          const { gap, additionalMarksRequired } = calcGap(sObt, req);
          const st = sObt >= req ? STATUS.CLEARED : STATUS.NOT_CLEARED;
          if (st === STATUS.NOT_CLEARED) anySecFail = true;
          sectionResults.push({ name: s.name, obtained: sObt, maximum: sMax, minRequired: req, historicalCutoff: null, gap, additionalMarksRequired, status: st });
        } else {
          anySecUnknown = true;
          sectionResults.push({ name: s.name, obtained: sObt, maximum: sMax, minRequired: null, historicalCutoff: null, gap: null, additionalMarksRequired: null, status: STATUS.NOT_VERIFIED });
        }
        return;
      }

      if (rule.sectionalPolicy === 'PART_B_35') {
        if (sNorm.includes('part b')) {
          anySecApplicable = true;
          const req = (sMax * 35) / 100;
          const { gap, additionalMarksRequired } = calcGap(sObt, req);
          const st = sObt >= req ? STATUS.CLEARED : STATUS.NOT_CLEARED;
          if (st === STATUS.NOT_CLEARED) anySecFail = true;
          sectionResults.push({ name: s.name, obtained: sObt, maximum: sMax, minRequired: req, historicalCutoff: null, gap, additionalMarksRequired, status: st });
        } else {
          const pct = rule.overallMinPercentByCategory && rule.overallMinPercentByCategory[category];
          if (typeof pct === 'number') {
            anySecApplicable = true;
            const req = (sMax * pct) / 100;
            const { gap, additionalMarksRequired } = calcGap(sObt, req);
            const st = sObt >= req ? STATUS.CLEARED : STATUS.NOT_CLEARED;
            if (st === STATUS.NOT_CLEARED) anySecFail = true;
            sectionResults.push({ name: s.name, obtained: sObt, maximum: sMax, minRequired: req, historicalCutoff: null, gap, additionalMarksRequired, status: st });
          } else {
            anySecUnknown = true;
            sectionResults.push({ name: s.name, obtained: sObt, maximum: sMax, minRequired: null, historicalCutoff: null, gap: null, additionalMarksRequired: null, status: STATUS.NOT_VERIFIED });
          }
        }
        return;
      }

      // Default: unknown sectional rule -> NOT VERIFIED (never substitute arbitrary %)
      anySecUnknown = true;
      sectionResults.push({
        name: s.name, obtained: sObt, maximum: sMax,
        minRequired: null, historicalCutoff: null,
        gap: null, additionalMarksRequired: null,
        status: STATUS.NOT_VERIFIED,
      });
    });

    const sectionalMinStatus = rule.sectionalPolicy === 'NONE'
      ? STATUS.NOT_APPLICABLE
      : anySecFail ? STATUS.NOT_CLEARED
        : anySecUnknown ? STATUS.NOT_VERIFIED
          : anySecApplicable ? STATUS.CLEARED : STATUS.INSUFFICIENT_DATA;

    // Overall minimum qualifying marks
    let overallMinRequired = null;
    let resolvedCycle = safeInput.cycle || (benchmark && benchmark.year) || null;
    if (rule.annualQualifyingMarks && typeof rule.annualQualifyingMarks === 'object') {
      const years = Object.keys(rule.annualQualifyingMarks).sort().reverse();
      const targetYear = resolvedCycle && rule.annualQualifyingMarks[String(resolvedCycle)] ? String(resolvedCycle) : years[0];
      if (targetYear && rule.annualQualifyingMarks[targetYear]) {
        const val = rule.annualQualifyingMarks[targetYear][category];
        if (typeof val === 'number') {
          overallMinRequired = val;
          resolvedCycle = targetYear;
        }
      }
    } else if (typeof rule.overallMinPercent === 'number') {
      overallMinRequired = (overallMax * rule.overallMinPercent) / 100;
    } else if (rule.overallMinPercentByCategory && typeof rule.overallMinPercentByCategory[category] === 'number') {
      overallMinRequired = (overallMax * rule.overallMinPercentByCategory[category]) / 100;
    }

    // For UPSC CSE Prelims: never add CSAT to GS-I for overall cutoff comparison
    let effectiveOverallObt = overallObtained;
    let effectiveOverallMax = overallMax;
    if (examKey === 'upsc-cse') {
      const gsSection = sections.find((s) => !norm(s.name).includes('csat') && !norm(s.name).includes('paper ii'));
      if (gsSection) {
        effectiveOverallObt = Number(gsSection.obtained || 0);
        effectiveOverallMax = Number(gsSection.maximum || 0);
        warnings.push('UPSC CSE Prelims: CSAT marks are qualifying only (33% / 66 marks) and are excluded from the GS-I overall cutoff comparison.');
      }
    }

    const historicalCutoff = getVerifiedNumeric(safeInput.historicalCutoffByCategory, category)
      ?? getVerifiedNumeric(benchmark && benchmark.officialCutoffs, category);

    const overallMinGap = calcGap(effectiveOverallObt, overallMinRequired);
    const overallCutoffGap = calcGap(effectiveOverallObt, historicalCutoff);

    const overallMinStatus = overallMinRequired === null
      ? (rule.overallPolicy === 'ANNUAL_PUBLISHED_ONLY' || rule.overallPolicy === 'NOT_VERIFIED' ? STATUS.NOT_VERIFIED : STATUS.NOT_VERIFIED)
      : (effectiveOverallObt >= overallMinRequired ? STATUS.CLEARED : STATUS.NOT_CLEARED);

    const overallCutoffStatus = historicalCutoff === null
      ? STATUS.NOT_VERIFIED
      : (effectiveOverallObt >= historicalCutoff ? STATUS.CLEARED : STATUS.NOT_CLEARED);

    // Final verdict combining sectional + overall rules strictly
    let finalStatus;
    let finalVerdict;
    const overallFailed = overallMinStatus === STATUS.NOT_CLEARED || overallCutoffStatus === STATUS.NOT_CLEARED;
    const overallUnknown = overallMinStatus === STATUS.NOT_VERIFIED && overallCutoffStatus === STATUS.NOT_VERIFIED;

    if (anySecFail && !overallFailed) {
      finalStatus = STATUS.NOT_CLEARED;
      finalVerdict = 'Overall benchmark cleared, but a mandatory sectional requirement was NOT CLEARED.';
    } else if (anySecFail && overallFailed) {
      finalStatus = STATUS.NOT_CLEARED;
      finalVerdict = 'Both sectional and overall requirements were NOT CLEARED in this mock attempt.';
    } else if (overallFailed) {
      finalStatus = STATUS.NOT_CLEARED;
      finalVerdict = 'Overall mock benchmark NOT CLEARED.';
    } else if (sectionalMinStatus === STATUS.NOT_VERIFIED || overallUnknown) {
      finalStatus = STATUS.NOT_VERIFIED;
      finalVerdict = 'Some mandatory cutoff requirements are NOT VERIFIED in the central database. No unconditional qualification verdict is issued.';
    } else {
      finalStatus = STATUS.CLEARED;
      finalVerdict = historicalCutoff !== null
        ? 'Mock score CLEARED the applicable sectional and overall historical reference thresholds (not an actual recruitment selection).'
        : 'Mock score CLEARED the applicable historical minimum qualifying rule(s). Selection cutoff is NOT VERIFIED.';
    }

    const displayOverallReq = overallMinRequired !== null ? overallMinRequired : historicalCutoff;
    const displayGap = displayOverallReq !== null ? calcGap(effectiveOverallObt, displayOverallReq) : { gap: null, additionalMarksRequired: null };

    return {
      examKey,
      examName: rule.name,
      category,
      stage: safeInput.stage || (benchmark && benchmark.stage) || null,
      benchmarkYear: resolvedCycle,
      sourceRef: (benchmark && benchmark.officialSourceUrl) || rule.sourceRef,
      verificationStatus: (benchmark && benchmark.verificationStatus) || rule.verificationStatus,
      isComparable: true,
      sectionalMinStatus,
      sectionalCutoffStatus: historicalCutoff === null ? STATUS.NOT_VERIFIED : STATUS.NOT_APPLICABLE,
      overallMinStatus,
      overallCutoffStatus,
      sections: sectionResults,
      overall: {
        obtained: effectiveOverallObt,
        maximum: effectiveOverallMax,
        minRequired: overallMinRequired,
        historicalCutoff,
        gap: displayGap.gap,
        additionalMarksRequired: displayGap.additionalMarksRequired,
        minGap: overallMinGap.gap,
        cutoffGap: overallCutoffGap.gap,
        status: finalStatus,
      },
      finalStatus,
      finalVerdict,
      warnings,
    };
  }

  function buildNonComparable(rule, examKey, category, safeInput, sections, overallObtained, overallMax, benchmark, warnings, reason) {
    return {
      examKey,
      examName: rule.name,
      category,
      stage: safeInput.stage || null,
      benchmarkYear: safeInput.cycle || (benchmark && benchmark.year) || null,
      sourceRef: rule.sourceRef,
      verificationStatus: rule.verificationStatus,
      isComparable: false,
      sectionalMinStatus: STATUS.NOT_DIRECTLY_COMPARABLE,
      sectionalCutoffStatus: STATUS.NOT_DIRECTLY_COMPARABLE,
      overallMinStatus: STATUS.NOT_DIRECTLY_COMPARABLE,
      overallCutoffStatus: STATUS.NOT_DIRECTLY_COMPARABLE,
      sections: sections.map((s) => ({
        name: s.name,
        obtained: Number(s.obtained || 0),
        maximum: Number(s.maximum || 0),
        minRequired: null,
        historicalCutoff: null,
        gap: null,
        additionalMarksRequired: null,
        status: STATUS.NOT_DIRECTLY_COMPARABLE,
      })),
      overall: {
        obtained: overallObtained,
        maximum: overallMax,
        minRequired: null,
        historicalCutoff: null,
        gap: null,
        additionalMarksRequired: null,
        status: STATUS.NOT_DIRECTLY_COMPARABLE,
      },
      finalStatus: STATUS.NOT_DIRECTLY_COMPARABLE,
      finalVerdict: reason,
      warnings,
    };
  }

  return {
    STATUS,
    evaluateQualification,
    resolveExamKey,
    normalizeCategory,
    roundDisplay,
    calcGap,
  };
});
