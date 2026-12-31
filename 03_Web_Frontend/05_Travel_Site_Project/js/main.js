/* ========== 鹭岛漫游 · 公共脚本 ========== */

/* ---------- 轻提示 ---------- */
function showToast(text) {
  var toast = document.getElementById("toast");
  if (!toast) return;
  toast.textContent = text;
  toast.classList.add("show");
  clearTimeout(showToast.timer);
  showToast.timer = setTimeout(function () {
    toast.classList.remove("show");
  }, 1800);
}

/* ---------- 1. 手机端导航展开/收起 ---------- */
(function initNav() {
  var toggle = document.getElementById("navToggle");
  var nav = document.getElementById("nav");
  if (!toggle || !nav) return;

  toggle.addEventListener("click", function () {
    var opened = nav.classList.toggle("open");
    toggle.textContent = opened ? "关闭" : "菜单";
    toggle.setAttribute("aria-expanded", opened ? "true" : "false");
  });
})();

/* ---------- 2. 首页轮播图 ---------- */
(function initCarousel() {
  var carousel = document.getElementById("carousel");
  if (!carousel) return;

  var slides = carousel.querySelectorAll(".slide");
  var dotsBox = document.getElementById("carDots");
  var current = 0;
  var timer = null;

  // 根据幻灯片数量生成小圆点
  slides.forEach(function (slide, i) {
    var dot = document.createElement("button");
    dot.className = "dot" + (i === 0 ? " active" : "");
    dot.setAttribute("aria-label", "第 " + (i + 1) + " 张");
    dot.addEventListener("click", function () {
      goTo(i);
    });
    dotsBox.appendChild(dot);
  });
  var dots = dotsBox.querySelectorAll(".dot");

  function goTo(index) {
    current = (index + slides.length) % slides.length;
    slides.forEach(function (slide, i) {
      slide.classList.toggle("active", i === current);
    });
    dots.forEach(function (dot, i) {
      dot.classList.toggle("active", i === current);
    });
  }

  function next() {
    goTo(current + 1);
  }

  function startAuto() {
    stopAuto();
    timer = setInterval(next, 4000);
  }

  function stopAuto() {
    if (timer !== null) {
      clearInterval(timer);
      timer = null;
    }
  }

  document.getElementById("carNext").addEventListener("click", function () {
    next();
    startAuto();
  });
  document.getElementById("carPrev").addEventListener("click", function () {
    goTo(current - 1);
    startAuto();
  });

  // 鼠标移入暂停，移出继续
  carousel.addEventListener("mouseenter", stopAuto);
  carousel.addEventListener("mouseleave", startAuto);

  startAuto();
})();

/* ---------- 3. 首页实时时钟 + 除夕倒计时 ---------- */
(function initClock() {
  var clockText = document.getElementById("clockText");
  if (!clockText) return;

  var weekArr = ["星期日", "星期一", "星期二", "星期三", "星期四", "星期五", "星期六"];

  function pad(num) {
    return num < 10 ? "0" + num : "" + num;
  }

  function updateClock() {
    var now = new Date();
    var dateStr =
      now.getFullYear() + "年" + (now.getMonth() + 1) + "月" + now.getDate() + "日";
    var timeStr =
      pad(now.getHours()) + ":" + pad(now.getMinutes()) + ":" + pad(now.getSeconds());
    clockText.textContent = timeStr;
    document.getElementById("clockWeek").textContent =
      dateStr + " " + weekArr[now.getDay()];
  }

  function updateCountdown() {
    var now = new Date();
    // 目标：2027 年除夕（农历腊月二十九，2 月 5 日）0 点
    var target = new Date(2027, 1, 5, 0, 0, 0);
    var diff = target - now;

    if (diff <= 0) {
      document.getElementById("cdDay").textContent = "0";
      document.getElementById("cdHour").textContent = "00";
      document.getElementById("cdMin").textContent = "00";
      document.getElementById("cdSec").textContent = "00";
      return;
    }

    var day = Math.floor(diff / (1000 * 60 * 60 * 24));
    var hour = Math.floor((diff / (1000 * 60 * 60)) % 24);
    var min = Math.floor((diff / (1000 * 60)) % 60);
    var sec = Math.floor((diff / 1000) % 60);

    document.getElementById("cdDay").textContent = day;
    document.getElementById("cdHour").textContent = pad(hour);
    document.getElementById("cdMin").textContent = pad(min);
    document.getElementById("cdSec").textContent = pad(sec);
  }

  updateClock();
  updateCountdown();
  setInterval(function () {
    updateClock();
    updateCountdown();
  }, 1000);
})();

/* ---------- 4. 通用筛选（景点 / 美食） ---------- */
function initFilter(barId, itemSelector) {
  var bar = document.getElementById(barId);
  if (!bar) return;

  bar.addEventListener("click", function (e) {
    var btn = e.target.closest(".filter-btn");
    if (!btn) return;

    bar.querySelectorAll(".filter-btn").forEach(function (b) {
      b.classList.remove("active");
    });
    btn.classList.add("active");

    var type = btn.dataset.filter;
    document.querySelectorAll(itemSelector).forEach(function (item) {
      var match = type === "all" || item.dataset.cat === type;
      item.classList.toggle("is-hidden", !match);
    });
  });
}

initFilter("spotFilter", "#spotList .spot-card");
initFilter("foodFilter", "#foodList .food-card");

/* ---------- 5. 景点页：我的行程（localStorage） ---------- */
(function initItinerary() {
  var list = document.getElementById("itineraryList");
  if (!list) return;

  var countEl = document.getElementById("itineraryCount");
  var clearBtn = document.getElementById("clearItinerary");
  var STORE_KEY = "xiamen-itinerary";
  var items = [];

  try {
    items = JSON.parse(localStorage.getItem(STORE_KEY)) || [];
  } catch (err) {
    items = [];
  }

  function save() {
    localStorage.setItem(STORE_KEY, JSON.stringify(items));
  }

  function render() {
    list.innerHTML = "";
    if (items.length === 0) {
      var empty = document.createElement("li");
      empty.className = "empty";
      empty.textContent = "还没有添加景点。";
      list.appendChild(empty);
    } else {
      items.forEach(function (item) {
        var li = document.createElement("li");
        var name = document.createElement("span");
        name.textContent = item.name;
        var del = document.createElement("button");
        del.type = "button";
        del.className = "del";
        del.dataset.id = item.id;
        del.textContent = "移除";
        li.appendChild(name);
        li.appendChild(del);
        list.appendChild(li);
      });
    }

    countEl.textContent = items.length;

    // 同步所有“加入行程”按钮的样式和文字
    document.querySelectorAll(".add-btn").forEach(function (btn) {
      var added = items.some(function (item) {
        return item.id === btn.dataset.id;
      });
      btn.classList.toggle("added", added);
      btn.textContent = added ? "✓ 已在行程中" : "＋ 加入行程";
    });
  }

  document.querySelectorAll(".add-btn").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var id = btn.dataset.id;
      var name = btn.dataset.name;
      var index = items.findIndex(function (item) {
        return item.id === id;
      });

      if (index > -1) {
        items.splice(index, 1);
        showToast("已从行程移除：" + name);
      } else {
        items.push({ id: id, name: name });
        showToast("已加入行程：" + name);
      }
      save();
      render();
    });
  });

  list.addEventListener("click", function (e) {
    var del = e.target.closest(".del");
    if (!del) return;
    var id = del.dataset.id;
    var target = items.find(function (item) {
      return item.id === id;
    });
    items = items.filter(function (item) {
      return item.id !== id;
    });
    save();
    render();
    if (target) showToast("已移除：" + target.name);
  });

  clearBtn.addEventListener("click", function () {
    if (items.length === 0) return;
    items = [];
    save();
    render();
    showToast("行程已清空");
  });

  render();
})();

/* ---------- 6. 美食页：随机推荐 ---------- */
(function initPick() {
  var btn = document.getElementById("pickBtn");
  if (!btn) return;

  var result = document.getElementById("pickResult");
  var picks = [
    { name: "沙茶面", reason: "早上或中午来一碗，汤底甜中带辣，第一次吃最稳。" },
    { name: "海蛎煎", reason: "刚出锅边缘焦脆，配甜辣酱，当下午茶刚好。" },
    { name: "土笋冻", reason: "天热没胃口的时候来一份，冰冰凉凉很解腻。" },
    { name: "姜母鸭", reason: "晚饭想吃点扎实的，半只鸭一锅姜，汤汁拌饭。" },
    { name: "花生汤", reason: "早餐配油条，或者逛累了找家小店坐下来歇脚。" },
    { name: "烧肉粽", reason: "赶路的时候带一个，有肉有蛋有栗子，顶饱。" }
  ];
  var last = -1;

  btn.addEventListener("click", function () {
    var index;
    do {
      index = Math.floor(Math.random() * picks.length);
    } while (index === last && picks.length > 1);

    last = index;
    result.textContent = "就吃「" + picks[index].name + "」——" + picks[index].reason;
  });
})();

/* ---------- 7. 导航栏：滚到浅色区块时文字变深 ---------- */
(function initHeaderTone() {
  var header = document.getElementById("siteHeader");
  if (!header) return;

  var lightEls = document.querySelectorAll('[data-nav="light"]');

  function update() {
    var light = false;
    lightEls.forEach(function (el) {
      var rect = el.getBoundingClientRect();
      if (rect.top <= 28 && rect.bottom > 28) light = true;
    });
    header.classList.toggle("is-light", light);
  }

  window.addEventListener("scroll", update, { passive: true });
  window.addEventListener("resize", update);
  update();
})();

/* ---------- 8. 导航栏实时时间 ---------- */
(function initNavTime() {
  var el = document.getElementById("navTime");
  if (!el) return;

  function pad2(num) {
    return num < 10 ? "0" + num : "" + num;
  }

  function tick() {
    var now = new Date();
    el.textContent = pad2(now.getHours()) + ":" + pad2(now.getMinutes()) + ":" + pad2(now.getSeconds());
  }

  tick();
  setInterval(tick, 1000);
})();

/* ---------- 9. 首页精选景点：悬停切换预览图 ---------- */
(function initIndexPreview() {
  var list = document.getElementById("indexList");
  if (!list) return;

  var img = document.querySelector("#indexPreview img");

  list.querySelectorAll(".index-row").forEach(function (row) {
    function show() {
      if (!img || !row.dataset.img) return;
      img.src = row.dataset.img;
      img.alt = row.dataset.name || "";
    }
    row.addEventListener("mouseenter", show);
    row.addEventListener("focus", show);
  });
})();

/* ---------- 10. 手机端菜单展开时锁定页面滚动 ---------- */
(function initMenuLock() {
  var toggle = document.getElementById("navToggle");
  var nav = document.getElementById("nav");
  if (!toggle || !nav) return;

  toggle.addEventListener("click", function () {
    document.body.classList.toggle("menu-open", nav.classList.contains("open"));
  });
})();

/* ---------- 11. 首页海浪环境音播放按钮 ---------- */
(function initWaveAudio() {
  var btn = document.getElementById("waveToggle");
  if (!btn) return;

  var audio = new Audio("files/xiamen-waves.wav");
  audio.loop = true;

  btn.addEventListener("click", function () {
    if (audio.paused) {
      var p = audio.play();
      if (p && typeof p.catch === "function") {
        p.catch(function () {
          btn.textContent = "▶ 播放海浪声";
        });
      }
      btn.textContent = "❚❚ 暂停海浪声";
    } else {
      audio.pause();
      btn.textContent = "▶ 播放海浪声";
    }
  });
})();
