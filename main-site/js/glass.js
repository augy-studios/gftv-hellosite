// Liquid glass on the header, the GFTV links, the update bar and the dialogs.
// Content cards stay plain. High or Low is picked in the theme dialog.
import { startGlass } from './glass-page.js';

startGlass({
  shapes: false, // the background shapes are already there
  lens: [
    { select: '.site-header', under: true },
    '.gftv-links a',
    '.update-notice',
    '.modal',
  ],
});
