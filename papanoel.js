(() => {
 'use strict';
 if (document.querySelector('.santa-passage')) return;
 const source = document.currentScript.src;
 const passage = document.createElement('div');
 passage.className = 'santa-passage';
 passage.setAttribute('aria-hidden', 'true');
 const santa = document.createElement('img');
 santa.src = new URL('images/papanoel-trineo.png', source).href;
 santa.alt = '';
 santa.width = 1536;
 santa.height = 1024;
 passage.append(santa);
 document.body.append(passage);
})();
