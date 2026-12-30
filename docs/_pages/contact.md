---
title: Contact
description: Send Huan Li a note about a project, a book or an essay.
styles: [reading]
permalink: /contact.html
---

<form class="contact-form" action="https://formspree.io/{{ site.email }}" method="post">
  <p>Have a question about a project or a thought on something you read? Send me a note.</p>
  <label for="name">Your name</label>
  <input class="form-control" type="text" name="name" id="name" autocomplete="name" required>
  <label for="email">Email address</label>
  <input class="form-control" type="email" name="_replyto" id="email" autocomplete="email" required>
  <label for="message">Message</label>
  <textarea class="form-control" rows="6" name="message" id="message" required></textarea>
  <button class="cta" type="submit">Send message {% include arrow.html %}</button>
  <p>Or email <a href="mailto:{{ site.email }}">{{ site.email }}</a></p>
</form>
