import { describe, expect, it } from 'vitest';
import {
  DAY, HOUR, RANK_LADDER, addMerit, applyDecay, bumpCounters, dayKey, freshGame, meritFor, rankAt, settleLevel, earnHeart, freshHearts, freshStreak, lessonXp, loseHeart, normalizeHearts,
  periodEnd, periodStartKey, touchStreak, visibleStreak, weekStartKey,
} from '../src';

// 2 Nov 2026 is a Monday. 19:30 UTC is already 23:30 in Baku.
const MON = Date.UTC(2026, 10, 2, 8);

describe('time (Baku)', () => {
  it('uses UTC+4 day boundaries', () => {
    expect(dayKey(Date.UTC(2026, 10, 2, 19, 59))).toBe('2026-11-02');
    expect(dayKey(Date.UTC(2026, 10, 2, 20, 0))).toBe('2026-11-03');
  });
  it('starts weeks on Monday', () => {
    expect(weekStartKey(MON + 3 * DAY)).toBe('2026-11-02');
    expect(weekStartKey(MON - DAY)).toBe('2026-10-26');
    expect(periodStartKey('month', MON)).toBe('2026-11-01');
    expect(periodEnd('week', '2026-11-02')).toBe(Date.UTC(2026, 10, 8, 20));
  });
});

describe('hearts', () => {
  it('locks for 4 hours after the third mistake, then refills', () => {
    let h = freshHearts(MON);
    h = loseHeart(h, MON);
    h = loseHeart(h, MON);
    expect(h.lockedUntil).toBeNull();
    h = loseHeart(h, MON);
    expect(h.current).toBe(0);
    expect(h.lockedUntil).toBe(MON + 4 * HOUR);
    expect(normalizeHearts(h, MON + 3 * HOUR).current).toBe(0);
    expect(normalizeHearts(h, MON + 4 * HOUR).current).toBe(3);
  });
  it('refills partly used hearts on a new day and caps earned hearts at two', () => {
    let h = loseHeart(freshHearts(MON), MON);
    expect(normalizeHearts(h, MON + DAY).current).toBe(3);
    h = loseHeart(loseHeart(loseHeart(freshHearts(MON), MON), MON), MON);
    h = earnHeart(h);
    expect(h.current).toBe(1);
    expect(h.lockedUntil).toBeNull();
    h = earnHeart(loseHeart(h, MON));
    expect(h.earnedToday).toBe(2);
    expect(earnHeart(loseHeart(h, MON)).earnedToday).toBe(2);
  });
});

describe('xp', () => {
  it('halves the first replay within a week and gives nothing after', () => {
    expect(lessonXp(8, 8, 0)).toBe(23);
    expect(lessonXp(6, 8, 0)).toBe(16);
    expect(lessonXp(8, 8, 1)).toBe(12);
    expect(lessonXp(8, 8, 2)).toBe(0);
  });
});

describe('streak', () => {
  it('counts consecutive Baku days and resets after a gap', () => {
    let s = freshStreak(MON);
    s = touchStreak(s, MON, false);
    s = touchStreak(s, MON + HOUR, false);
    expect(s.current).toBe(1);
    s = touchStreak(s, MON + DAY, false);
    expect(s.current).toBe(2);
    expect(visibleStreak(s, MON + 3 * DAY, false)).toBe(0);
    s = touchStreak(s, MON + 3 * DAY, false);
    expect(s.current).toBe(1);
    expect(s.longest).toBe(2);
  });
  it('lets premium freezes cover a missed day', () => {
    let s = { ...freshStreak(MON), freezesLeft: 2 };
    s = touchStreak(s, MON, true);
    s = touchStreak(s, MON + 2 * DAY, true);
    expect(s.current).toBe(2);
    expect(s.freezesLeft).toBe(1);
  });
});

describe('military ranks', () => {
  it('starts at Gizir and climbs with merit, generals also need a streak', () => {
    let g = freshGame(MON);
    expect(rankAt(g.level).code).toBe('gizir');
    g = addMerit(g, 50, 1);
    expect(rankAt(g.level).code).toBe('bg');
    g = addMerit(g, 70, 1);
    expect(rankAt(g.level).code).toBe('kl');
    g = addMerit(g, 1080, 3);
    expect(rankAt(g.level).code).toBe('kapitan');
    g = addMerit(g, 8000, 5);
    expect(rankAt(g.level).code).toBe('polkovnik');
    g = settleLevel(g, 14);
    expect(rankAt(g.level).code).toBe('gm');
    expect(RANK_LADDER.map((r) => r.minMerit)).toEqual([...RANK_LADDER.map((r) => r.minMerit)].sort((a, b) => a - b));
  });

  it('gives more merit for a longer streak', () => {
    expect(meritFor(100, 0)).toBe(100);
    expect(meritFor(100, 30)).toBe(200);
    expect(meritFor(100, 90)).toBe(200);
  });

  it('slides an officer down to Kiçik leytenant, not further, while the learner stays away', () => {
    let g = addMerit(freshGame(MON), 1200, 3);
    const streak = { ...freshStreak(MON), lastDay: dayKey(MON), current: 3 };
    g = applyDecay(g, streak, MON + 3 * DAY);
    expect(g.merit).toBe(1200 - 80 - 80);
    expect(rankAt(g.level).code).toBe('kapitan');
    // Applying again on the same day changes nothing.
    expect(applyDecay(g, streak, MON + 3 * DAY)).toEqual(g);
    g = applyDecay(g, streak, MON + 60 * DAY);
    expect(g.merit).toBe(0);
    expect(rankAt(g.level).code).toBe('kl');
  });

  it('takes little from a beginner for a missed day, and never goes below Gizir and zero', () => {
    let g = addMerit(freshGame(MON), 60, 1);
    const streak = { ...freshStreak(MON), lastDay: dayKey(MON), current: 1 };
    g = applyDecay(g, streak, MON + 2 * DAY);
    expect([g.merit, rankAt(g.level).code]).toEqual([40, 'gizir']);
    g = addMerit(g, -60, 0);
    expect([g.merit, rankAt(g.level).code]).toEqual([0, 'gizir']);
  });

  it('awards degrees as counters grow', () => {
    let { game, gained } = bumpCounters(freshGame(MON), { lessons: 1 }, MON);
    expect(gained).toEqual([{ id: 'lesson', title: 'Təlim nişanı', tier: 1 }]);
    ({ game, gained } = bumpCounters(game, { lessons: 1 }, MON));
    expect(gained).toEqual([]);
    ({ game, gained } = bumpCounters(game, {}, MON, { bestStreak: 30 }));
    expect(gained).toEqual([{ id: 'streak', title: 'Dəmir iradə', tier: 2 }]);
  });
});

describe('Premium allow-list', () => {
  it('gives Premium only to the listed e-mails while Premium is closed', async () => {
    const { isPremium, premiumSettings } = await import('../src/gamification');
    const before = premiumSettings.emails;
    premiumSettings.emails = ['owner@example.com'];
    try {
      expect(premiumSettings.available).toBe(false);
      expect(isPremium({ premiumUntil: null, email: 'Owner@Example.com ' }, 0)).toBe(true);
      expect(isPremium({ premiumUntil: null, email: 'someone@example.com' }, 0)).toBe(false);
      expect(isPremium({ premiumUntil: Date.now() + 1e9, email: 'someone@example.com' }, Date.now())).toBe(false);
      expect(isPremium({ premiumUntil: null }, 0)).toBe(false);
    } finally {
      premiumSettings.emails = before;
    }
  });
});
