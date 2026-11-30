/* 신사우·마리마리 AI 비서실 — 화면 스크립트 */
(() => {
  'use strict';

  /* ── 비서 데이터 ───────────────────────────────────────── */
  const PEOPLE = {
    mari: {
      name: '마리마리',
      role: '신영호 대표님의 비서',
      tags: '스레드 · 인스타',
      color: '#8FD3F4',
      tint: '#E8F6FE',
      state: '가동 중',
      dateLabel: '11.29 (일)',
      bubble: '스레드 4편·인스타 감사 댓글 담당! 오늘도 천안 산더미물갈비 알리는 중',
      bubbleOpen: '오늘 스레드 4편 다 올렸습니다. 17:30 신사우는 쌍란 볶음밥 실화로 썼어요.',
      anchor: { x: 46, y: 31 },
      duties: ['스레드 하루 4편 (신사우 2 · 마리마리 2)', '인스타 방문 감사 댓글', '스레드 소통 댓글·대댓글', '손님 실사 사진 선별', '글 반응 분석 → 다음 글감'],
      timeline: [
        ['11:15', '신사우물갈비 스레드 1편 게시', ''],
        ['14:00', '마리마리닭강정 스레드 — "기본인 후라이드가 제일 맛있어야"', ''],
        ['14:30', '신사우물갈비 인스타 방문 감사 댓글 <b>3건</b>', ''],
        ['14:40', '스레드 소통 댓글 5건 · 대댓글 1건', ''],
        ['17:30', '신사우물갈비 스레드 — 쌍란 볶음밥 실화', ''],
        ['19:00', '마리마리닭강정 스레드 1편 게시', ''],
        ['00:17', '인스타·스레드 프로필명 4곳 키워드형으로 통일', '11.30']
      ],
      note: '스레드는 올리기 전에 초안을 먼저 보여 드리고 승인을 받은 뒤에 올립니다. 사진은 그려진 이미지 대신 손님이 남긴 실제 사진을 씁니다.'
    },
    marini: {
      name: '마린이',
      role: '사모님의 비서',
      tags: '리뷰 · 블로그 · 순위',
      color: '#FA9CB6',
      tint: '#FFEFF4',
      state: '가동 중',
      dateLabel: '11.29 (일)',
      bubble: '네이버·구글 리뷰 답글·블로그 감사 댓글·11시 순위 리포트 담당!',
      bubbleOpen: '오늘 리뷰 답글 111건 마무리했어요. 밤 11시 배치 21건까지 끝났습니다.',
      anchor: { x: 74, y: 33 },
      duties: ['네이버·구글 리뷰 답글 (하루 4회)', '블로그 방문 감사 댓글', '오전 10시 새소식·프로필 업데이트', '11시 검색 순위 리포트', '플레이스 정보 최신화'],
      timeline: [
        ['10:20', '네이버 새소식 2곳 · 구글 프로필 <b>3곳</b> 업데이트', ''],
        ['10:39', '리뷰 답글 <b>27건</b> (네이버 12 · 구글 15)', ''],
        ['10:46', '네이버 블로그 감사 댓글 <b>3건</b>', ''],
        ['11:12', '순위 리포트 — 배방 맛집 <b>29위 신규 진입</b> · 신부동 28위(▲34)', ''],
        ['14:21', '리뷰 답글 <b>32건</b> (네이버 26 · 구글 6)', ''],
        ['23:15', '리뷰 답글 <b>21건</b> (네이버 15 · 구글 6)', ''],
        ['02:27', '대표 메뉴명 「천안 산더미물갈비」 네이버·구글·다음 통일', '11.29']
      ],
      note: '답글은 손님이 쓴 말을 그대로 짚어 드리고, 불편을 말씀하신 리뷰는 따로 모아 확인을 받은 뒤 답합니다.'
    },
    mari2: {
      name: '마리마리2',
      role: '매장·배달 담당 비서',
      tags: '카카오맵 · 배달앱 · 손익',
      color: '#77D3A7',
      tint: '#EAFBF2',
      state: '검토 중',
      dateLabel: '11.30 (월)',
      bubble: '카카오맵·배달앱·매장 현장 손익·메뉴판 정렬 담당!',
      bubbleOpen: '배달 손익표 다시 계산해 뒀어요. 바꾸는 건 사장님 확인 받고 진행합니다.',
      anchor: { x: 71, y: 47 },
      duties: ['카카오맵·지도 정보 점검', '배달앱 손익 구조 점검', '메뉴판·대표 메뉴 정렬', '픽업·포장 동선 정리', '매장 현장 손익 점검'],
      timeline: [
        ['00:18', '유튜브 외식업 실전 영상 16편 학습 정리 — 배달 손익·재주문 할인·매장 운영', '11.30'],
        ['09:00', '브랜딩·매출 실행안 정리해 공유 — 배달 손익, 픽업가, 평일 숏폼', '검토'],
        ['—', '배달가 인상 폭·영업시간 조정·재주문 할인 예산 — 사장님 결정 대기', '대기'],
        ['—', '당근 지역 광고 시험안 — 예산 정해지면 시작', '대기']
      ],
      note: '배달가 인상 폭, 영업시간 조정, 재주문 할인 예산처럼 돈이 걸린 일은 정리만 해 두고 사장님 확인을 받은 뒤에 움직입니다.'
    },
    chatgpt: {
      name: 'ChatGPT',
      role: '외부 AI 참석자 · 검증 담당',
      tags: '토론 · 반론 · 검증',
      color: '#9ED9C4',
      tint: '#EAF8F3',
      state: '대기 중',
      dateLabel: '업무 배정 전',
      bubble: '토론에서 근거와 반론을 점검합니다. 실제 업무는 아직 배정 전이에요.',
      bubbleOpen: '업무 배정 전입니다. 배정되면 이 자리에 진행 내역이 올라옵니다.',
      anchor: { x: 10.3, y: 38.3 },
      duties: ['안건에 대한 반론·근거 점검', '가정(전제) 타당성 확인', '업무 배정 대기 (리뷰 답글 초안 등)'],
      timeline: [
        ['—', '비서실 합류 · 업무 배정 대기', '대기']
      ],
      note: '초안은 작성만 하고, 게시·발송은 사장님 승인 뒤에만 진행합니다.'
    },
    claude: {
      name: 'Claude',
      role: '외부 AI 참석자 · 전제 점검 담당',
      tags: '토론 · 전제 점검 · 실행안',
      color: '#F4A97E',
      tint: '#FFF1E8',
      state: '대기 중',
      dateLabel: '업무 배정 전',
      bubble: '토론에서 전제를 점검하고 실행안의 실현 가능성을 따집니다.',
      bubbleOpen: '업무 배정 전입니다. 배정되면 이 자리에 진행 내역이 올라옵니다.',
      anchor: { x: 10.3, y: 56.7 },
      duties: ['안건의 전제 목록화 및 검증 여부 표시', '실행안의 비용·시간·인력 점검', '업무 배정 대기 (스레드 문구 검수 등)'],
      timeline: [
        ['—', '비서실 합류 · 업무 배정 대기', '대기']
      ],
      note: '근거가 없는 주장은 가설로 표시하고, 실행안은 실현 가능성을 먼저 따집니다.'
    }
  };

  const ORDER = ['mari', 'marini', 'mari2', 'chatgpt', 'claude'];

  /* ── 비서실 한마디 ─────────────────────────────────────── */
  const CHAT = [
    { who: 'mari', time: '09:40', text: '오늘 신사우 11시 15분 글, 어제 손님 실사로 갈게요. 첫 줄은 후킹부터.' },
    { who: 'marini', time: '09:42', text: '네, 저는 10시 새소식 먼저 올리고 10시 40분에 리뷰 답글 들어갑니다.' },
    { who: 'mari2', time: '09:44', text: '배달 손익표 다시 계산해 뒀어요. 픽업은 매장가 그대로 가는 게 맞습니다.' },
    { who: 'mari', time: '11:18', text: '11시 15분 신사우 글 올렸습니다. 사진은 손님 실사예요.' },
    { who: 'marini', time: '11:20', text: '순위 리포트 — 배방 맛집 29위 신규 진입, 신부동 28위로 ▲34 올랐어요.' },
    { who: 'mari', time: '14:35', text: '마리마리 2시 글 게시 완료. 인스타 감사 댓글 3건도 달았습니다.' },
    { who: 'mari2', time: '15:10', text: '메뉴판 순서랑 카카오맵 정보 점검안 정리했어요. 사장님 확인만 남았습니다.' },
    { who: 'mari', time: '18:05', text: '17시 30분 신사우 글 — 쌍란 나온 날 손님이 첫 월급 날 다시 오신 이야기로 올렸어요.' },
    { who: 'marini', time: '23:16', text: '오늘 리뷰 답글 111건 마무리했습니다. 다들 고생했어요.' },
    { who: 'mari', time: '00:18', text: '인스타·스레드 프로필명 4곳 다 바꿨습니다 — 「천안 물갈비 | 신사우물갈비」.' }
  ];

  const REPLIES = {
    chatgpt: ['배정되면 근거와 반론부터 점검하겠습니다.'],
    claude: ['배정되면 전제 목록부터 만들겠습니다.'],
    mari: ['네 사장님! 17시 30분 신사우 차례 준비해서 초안 먼저 보여 드릴게요.',
      '확인했습니다. 오늘 글 반응 보고 내일 첫 줄 더 세게 잡아볼게요.',
      '그건 오늘 안으로 정리해서 내일 아침에 보고드리겠습니다.'],
    marini: ['네, 리뷰 답글은 정해진 시간에 맞춰 돌아갑니다. 새로 올라온 리뷰부터 볼게요.',
      '순위는 내일 11시에 다시 뽑아서 정리해 드릴게요.',
      '블로그 감사 댓글도 오늘 안에 마저 달아 두겠습니다.'],
    mari2: ['배달 손익은 숫자로만 정리해 두고, 바꾸는 건 사장님 결정 주시면 바로 움직이겠습니다.',
      '카카오맵 정보는 오늘 점검 끝났고, 영업시간만 다시 확인해 볼게요.',
      '메뉴판 순서안은 초안 단계입니다. 보시고 편하게 말씀해 주세요.']
  };

  /* ── 도우미 ───────────────────────────────────────────── */
  const $ = (sel, root = document) => root.querySelector(sel);
  const $$ = (sel, root = document) => Array.from(root.querySelectorAll(sel));

  const AVATAR = (c, extra = '') => `<svg viewBox="0 0 40 40" aria-hidden="true">
    <path d="M20 6c8 0 11.6 5.8 11.6 13.8C31.6 27 26.9 31 20 31S8.4 27 8.4 19.8C8.4 11.8 12 6 20 6z" fill="${c}"/>
    <circle cx="16.2" cy="19" r="2" fill="#3B2E2A"/><circle cx="23.8" cy="19" r="2" fill="#3B2E2A"/>
    <path d="M17.6 23.4c1.4 1.2 2.8 1.2 4.2 0" stroke="#3B2E2A" stroke-width="1.5" fill="none" stroke-linecap="round"/>${extra}</svg>`;

  let current = 'mari';
  let replyIdx = { mari: 0, marini: 0, mari2: 0, chatgpt: 0, claude: 0 };

  /* ── 시계 ─────────────────────────────────────────────── */
  const clockEl = $('#clock');
  const tick = () => {
    const now = new Date();
    const s = new Intl.DateTimeFormat('ko-KR', {
      timeZone: 'Asia/Seoul', hour: '2-digit', minute: '2-digit', hour12: false
    }).format(now);
    clockEl.textContent = s;
  };
  tick();
  setInterval(tick, 15000);

  /* ── 말풍선 ───────────────────────────────────────────── */
  const bubbleLayer = $('#bubbleLayer');
  function buildBubbles() {
    ORDER.forEach((key) => {
      const p = PEOPLE[key];
      const b = document.createElement('button');
      b.className = 'bubble';
      b.type = 'button';
      b.dataset.char = key;
      b.style.setProperty('--x', p.anchor.x);
      b.style.setProperty('--y', p.anchor.y);
      b.style.setProperty('--c', p.color);
      b.setAttribute('aria-label', `${p.name} — ${p.role}. 눌러서 오늘 한 일 보기`);
      b.innerHTML = `<span class="bubble-card">
          <span class="bubble-name"><i></i>${p.name}<em>${p.tags.split(' · ')[0]}</em></span>
          <span class="bubble-text"></span>
        </span>`;
      bubbleLayer.appendChild(b);
    });
    refreshBubbles();
  }

  function refreshBubbles() {
    $$('.bubble').forEach((b) => {
      const p = PEOPLE[b.dataset.char];
      const on = b.dataset.char === current;
      b.classList.toggle('active', on);
      b.querySelector('.bubble-text').textContent = on ? p.bubbleOpen : p.bubble;
    });
  }

  /* ── SVG 캐릭터 ───────────────────────────────────────── */
  function wireCharacters() {
    $$('g[data-char]').forEach((g) => {
      const key = g.dataset.char;
      const p = PEOPLE[key];
      g.setAttribute('tabindex', '0');
      g.setAttribute('role', 'button');
      g.setAttribute('aria-label', `${p.name}, ${p.role}`);
      g.addEventListener('click', () => select(key, true));
      g.addEventListener('keydown', (e) => {
        if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); select(key, true); }
      });
    });
  }

  /* ── 패널 ─────────────────────────────────────────────── */
  function renderPanel(key) {
    const p = PEOPLE[key];
    $('#panelAvatar').style.setProperty('--tint', p.tint);
    $('#panelAvatar').innerHTML = AVATAR(p.color);
    $('#panelName').textContent = p.name;
    const dateEl = $('#panelDate');
    if (dateEl) dateEl.textContent = p.dateLabel || '11.29 (일)';
    $('#panelRole').textContent = `${p.role} · ${p.tags}`;
    const chip = $('#panelState');
    chip.textContent = p.state;
    chip.classList.toggle('review', p.state !== '가동 중');

    const tl = $('#panelTimeline');
    tl.innerHTML = '';
    tl.style.setProperty('--c', p.color);
    p.timeline.forEach(([time, text, day], i) => {
      const li = document.createElement('li');
      if (day) li.classList.add('dim');
      const tag = day ? `<span class="tag">${day}</span>`
        : (text.includes('검토') ? '' : '');
      li.innerHTML = `<time>${time}</time>${text}${tag}`;
      li.style.setProperty('--c', p.color);
      if (i === 0) li.style.setProperty('--c', p.color);
      tl.appendChild(li);
    });

    const du = $('#panelDuties');
    du.innerHTML = p.duties.map((d) => `<li>${d}</li>`).join('');
    $('#panelNote').textContent = p.note;
  }

  function select(key, fromUser = false) {
    const p = PEOPLE[key];
    if (!p) return;
    current = key;
    $$('g[data-char]').forEach((g) => g.classList.toggle('selected', g.dataset.char === key));
    $$('.who').forEach((b) => b.setAttribute('aria-selected', String(b.dataset.char === key)));
    refreshBubbles();
    renderPanel(key);
    $('#office').classList.add('touched');
    const cap = $('#officeCaption');
    if (cap) cap.innerHTML = `<b>${p.name}</b> · ${p.tags} — ${p.bubbleOpen}`;
    const hint = $('.office-hint');
    if (hint && fromUser) hint.classList.add('hide');
  }

  /* ── 채팅 ─────────────────────────────────────────────── */
  const logEl = $('#chatLog');
  const typingEl = $('#typing');
  const typingWho = $('#typingWho');

  function msgNode(entry) {
    const el = document.createElement('div');
    if (entry.who === 'me') {
      el.className = 'msg me';
      el.innerHTML = `<span class="msg-avatar">사장</span>
        <span class="msg-main">
          <span class="msg-top"><span class="msg-name">사장님</span><span class="msg-time">${entry.time}</span></span>
          <span class="msg-text">${escapeHtml(entry.text)}</span>
        </span>`;
      return el;
    }
    const p = PEOPLE[entry.who];
    el.className = 'msg';
    el.style.setProperty('--tint', p.tint);
    el.innerHTML = `<span class="msg-avatar">${AVATAR(p.color)}</span>
      <span class="msg-main">
        <span class="msg-top"><span class="msg-name">${p.name}</span><span class="msg-time">${entry.time}</span></span>
        <span class="msg-text">${entry.text}</span>
      </span>`;
    el.querySelector('.msg-avatar').addEventListener('click', () => select(entry.who, true));
    return el;
  }

  function escapeHtml(s) {
    return s.replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  }

  const nowTime = () => new Intl.DateTimeFormat('ko-KR', {
    timeZone: 'Asia/Seoul', hour: '2-digit', minute: '2-digit', hour12: false
  }).format(new Date());

  let chatStarted = false;
  let afterScript = null;
  function playChat() {
    if (chatStarted) return;
    chatStarted = true;
    const sep = document.createElement('div');
    sep.className = 'day-sep';
    sep.textContent = '11월 29일 (일) — 비서실 업무 일지';
    logEl.appendChild(sep);

    let i = 0;
    const step = () => {
      if (i >= CHAT.length) {
        typingEl.hidden = true;
        if (afterScript) { const fn = afterScript; afterScript = null; fn(); }
        return;
      }
      const entry = CHAT[i];
      typingWho.textContent = PEOPLE[entry.who].name;
      typingEl.hidden = false;
      logEl.appendChild(typingEl);
      logEl.scrollTop = logEl.scrollHeight;
      setTimeout(() => {
        typingEl.hidden = true;
        logEl.appendChild(msgNode(entry));
        logEl.scrollTop = logEl.scrollHeight;
        i += 1;
        setTimeout(step, 260);
      }, 620);
    };
    step();
  }

  // 화면에 들어오면 재생
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((e) => { if (e.isIntersecting) { playChat(); io.disconnect(); } });
    }, { threshold: 0.15 });
    io.observe($('.chat'));
  } else {
    playChat();
  }

  /* ── 입력 ─────────────────────────────────────────────── */
  $('#chatForm').addEventListener('submit', (e) => {
    e.preventDefault();
    const input = $('#chatInput');
    const text = input.value.trim();
    if (!text) return;
    const el = msgNode({ who: 'me', time: nowTime(), text });
    el.style.animation = 'none';
    el.style.opacity = '1';
    el.style.transform = 'none';
    input.value = '';

    const who = current;
    const pool = REPLIES[who];
    const reply = pool[replyIdx[who] % pool.length];
    replyIdx[who] += 1;

    const appendMine = () => {
      logEl.appendChild(el);
      logEl.scrollTop = logEl.scrollHeight;
    };

    const doReply = () => {
      setTimeout(() => {
        typingWho.textContent = PEOPLE[who].name;
        typingEl.hidden = false;
        logEl.appendChild(typingEl);
        logEl.scrollTop = logEl.scrollHeight;
        setTimeout(() => {
          typingEl.hidden = true;
          const node = msgNode({ who, time: nowTime(), text: reply });
          node.style.animation = 'none';
          node.style.opacity = '1';
          node.style.transform = 'none';
          logEl.appendChild(node);
          logEl.scrollTop = logEl.scrollHeight;
          const meta = $('.chat-meta');
          if (meta) meta.textContent = `5명 참여 · ${logEl.querySelectorAll('.msg').length}개`;
        }, 900);
      }, 420);
    };

    if (!chatStarted) {
      afterScript = () => { appendMine(); doReply(); };
      playChat();
    } else {
      appendMine();
      doReply();
    }
  });

  /* ── 시작 ─────────────────────────────────────────────── */
  buildBubbles();
  wireCharacters();
  renderPanel(current);
  $$('.who').forEach((b) => b.addEventListener('click', () => select(b.dataset.char, true)));
  $$('.bubble').forEach((b) => b.addEventListener('click', () => select(b.dataset.char, true)));
  select(current);
})();
