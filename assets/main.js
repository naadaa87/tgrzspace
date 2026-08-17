/* TGRZ SPACE — 사이트 동작 스크립트 */
(function () {
  'use strict';

  /* ---------- 모바일 메뉴 ---------- */
  var burger = document.querySelector('.burger');
  var nav = document.getElementById('nav');
  if (burger && nav) {
    burger.addEventListener('click', function () {
      var open = nav.classList.toggle('is-open');
      burger.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    nav.addEventListener('click', function (e) {
      if (e.target.tagName === 'A') {
        nav.classList.remove('is-open');
        burger.setAttribute('aria-expanded', 'false');
      }
    });
    window.addEventListener('resize', function () {
      if (window.innerWidth > 900) {
        nav.classList.remove('is-open');
        burger.setAttribute('aria-expanded', 'false');
      }
    });
  }

  /* ---------- 스크롤 진입 효과 ---------- */
  var reveal = document.querySelectorAll('.rv');
  if ('IntersectionObserver' in window && reveal.length) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          en.target.classList.add('is-in');
          io.unobserve(en.target);
        }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -8% 0px' });
    reveal.forEach(function (el) { io.observe(el); });
  } else {
    reveal.forEach(function (el) { el.classList.add('is-in'); });
  }

  /* ---------- 건물 단면도: 층별 전환 ---------- */
  var sect = document.querySelector('.sect');
  if (sect) {
    var run = function () {
      sect.classList.add('is-live');
      sect.querySelectorAll('.fl-body').forEach(function (el) { el.classList.add('is-on'); });
      sect.querySelectorAll('.fl-num').forEach(function (el) { el.classList.add('is-on'); });
    };
    if ('IntersectionObserver' in window) {
      var io2 = new IntersectionObserver(function (entries) {
        entries.forEach(function (en) {
          if (en.isIntersecting) { run(); io2.unobserve(en.target); }
        });
      }, { threshold: 0.3 });
      io2.observe(sect);
    } else { run(); }
  }

  /* ---------- 문의 폼: 메일 작성으로 연결 ---------- */
  var form = document.getElementById('inquiry');
  if (form) {
    var TO = 'spaceblank0100@gmail.com';
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var v = function (n) {
        var el = form.querySelector('[name="' + n + '"]');
        return el ? el.value.trim() : '';
      };
      var name = v('name');
      var addr = v('addr');
      if (!name || !addr) {
        alert('성함과 건물 주소는 입력해 주세요.');
        (name ? form.querySelector('[name="addr"]') : form.querySelector('[name="name"]')).focus();
        return;
      }
      var lines = [
        '■ 건물 검토 요청',
        '',
        '성함 / 회사   : ' + name,
        '연락처        : ' + v('phone'),
        '이메일        : ' + v('email'),
        '',
        '건물 주소     : ' + addr,
        '규모(층/면적) : ' + v('size'),
        '공실 현황     : ' + v('vacancy'),
        '희망 임대료   : ' + v('rent'),
        '',
        '추가 내용',
        '-----------------------------',
        v('memo'),
        '',
        '(tgrzspace.com 문의 양식)'
      ].join('\n');

      var href = 'mailto:' + TO +
        '?subject=' + encodeURIComponent('[건물 검토 요청] ' + addr + ' / ' + name) +
        '&body=' + encodeURIComponent(lines);

      window.location.href = href;

      var done = document.getElementById('form-done');
      if (done) { done.hidden = false; }
    });
  }

  /* ---------- 현재 연도 ---------- */
  var y = document.querySelectorAll('[data-year]');
  y.forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
