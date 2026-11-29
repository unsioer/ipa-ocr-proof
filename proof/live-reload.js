'use strict';

(() => {
 const version = document.querySelector('meta[name="proof-code-version"]')?.content;
 if (!version) return;

 function applyVersion(latest) {
  const notice = document.getElementById('reload-notice');
  if (latest && latest !== version) {
   if (!window.prepareProofReload || window.prepareProofReload()) {
    location.reload();
    return;
   }
   notice.textContent = '校对台有更新。保存所有未保存草稿后，网页会自动刷新。';
   notice.hidden = false;
  } else {
   notice.hidden = true;
  }
 }
 if(document.querySelector('meta[name="proof-collaboration"]')){
  window.checkProofVersion=applyVersion;
  return;
 }

 async function checkVersion() {
  try {
   const response = await fetch('../api/code-version', {cache:'no-store', signal:AbortSignal.timeout(5000)});
   if (response.ok) {
    applyVersion((await response.json()).version);
   }
  } catch {
   // The next poll also covers a temporary disconnect.
  }
  setTimeout(checkVersion, 2000);
 }

 setTimeout(checkVersion, 2000);
})();
