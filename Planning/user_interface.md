Django News Application – User Interface and UX Design

1. Introduction

The Django News Application, branded as **NewsHub**, provides a web-based platform for readers, journalists and editors.

The interface uses HTML and CSS to provide a consistent layout, clear navigation and accessible content. Application functionality is controlled by user roles and backend permissions.

2. Design Objectives

The user interface aims to:

- Provide simple and intuitive navigation.
- Make news articles easy to discover and read.
- Provide clear authentication processes.
- Allow journalists to create and manage articles and newsletters.
- Allow editors to review and approve submitted articles.
- Allow readers to manage their subscriptions.
- Maintain a consistent layout, colour scheme and typography.
- Support different screen sizes through responsive CSS.

3. General Website Layout

The application uses a shared base template to maintain a consistent structure across its pages.

Header and Navigation

The header includes:

- NewsHub application branding.
- A navigation link to the latest news.
- Login access for unauthenticated visitors.
- Logout access for authenticated users.

Main Content

The main content area displays information relevant to the selected page, including article listings, article details, forms, newsletters and pending articles.

Footer

The shared layout includes a footer containing application information and copyright details.

4. User Roles and Functionality

4.1 Reader

Readers can access approved news articles and available newsletters.

Reader functionality includes:

- Viewing the latest approved articles.
- Opening individual articles.
- Viewing newsletters.
- Managing publisher subscriptions.
- Managing journalist subscriptions.

Readers cannot create, edit or approve articles.

4.2 Journalist

Journalists can manage their own publishing content.

Journalist functionality includes:

- Creating articles.
- Editing their own articles.
- Deleting their own articles.
- Viewing their article approval status.
- Creating and managing newsletters.
- Associating approved articles with newsletters.
- Selecting a publisher for an article, where applicable.

New articles are created as unapproved and must be reviewed by an editor before becoming publicly available.

4.3 Editor

Editors are responsible for reviewing submitted articles and managing editorial content.

Editor functionality includes:

- Viewing pending articles.
- Reviewing submitted article content.
- Approving articles.
- Editing articles.
- Deleting articles.
- Managing newsletters.

Only authorised editors can approve articles.

5. Main Application Pages

5.1 Latest News Page

The latest news page displays approved articles.

Article listings provide information such as:

- Article title.
- Content preview.
- Author.
- Publisher, where applicable.
- Publication date.
- Link to view the full article.

5.2 Article Detail Page

The article detail page displays the selected article's information, including:

- Article title.
- Full article content.
- Journalist author.
- Publisher information, where applicable.
- Publication date.

Readers are restricted to approved articles.

5.3 Login Page

The login page allows registered users to authenticate and access functionality according to their assigned roles.

The page provides username and password fields, a login action and appropriate authentication feedback.

5.4 Article Creation and Editing Page

Journalists use the article form to create and update articles.

The form includes:

- Article title.
- Article content.
- Publisher selection, where applicable.
- Submission action.

Articles created by journalists remain unapproved until an editor reviews them.

5.5 Pending Articles Page

The pending articles page provides editors with access to submitted articles awaiting review.

Editors can inspect article information and access the approval workflow. Approval makes an article available as published content.

5.6 Newsletter Listing Page

The newsletter page displays available newsletters.

Newsletter information includes:

- Newsletter title.
- Description.
- Author.
- Creation date.
- Associated articles.

5.7 Newsletter Creation and Editing Page

Authorised journalists and editors can use the newsletter form to create and manage newsletters.

The form supports a newsletter title, description and association with approved articles.

5.8 Newsletter Deletion Confirmation Page

A confirmation page is provided before a newsletter is deleted, helping prevent accidental removal.

5.9 Subscription Management Page

Readers can manage their subscriptions to publishers and journalists. These subscriptions are used to filter the articles available through the subscribed-articles API endpoint.

6. Navigation Structure

The shared navigation provides access to the latest news and authentication options.

Additional functionality is accessed through the relevant application pages and is protected by backend role-based permissions.

The application supports the following role-specific workflows:

- Readers: browse articles, view newsletters and manage subscriptions.
- Journalists: create and manage their own articles and newsletters.
- Editors: review pending articles, approve content and manage editorial resources.

7. User Experience Considerations

The application follows these UX principles:

1. Consistent page layout through a shared base template.
2. Clear labels for buttons and form fields.
3. Helpful validation and authentication feedback.
4. Clear feedback after important actions.
5. Confirmation before newsletter deletion.
6. Readable article content and headings.
7. Consistent navigation and styling.
8. Role-based access to protected functionality.
9. Responsive page layouts.
10. Simple forms that minimise unnecessary user input.

8. Responsive Design

The application uses CSS to support responsive layouts across desktop, laptop, tablet and mobile screen sizes.

Page elements such as navigation, article cards and forms are styled to maintain readability and usability on different devices.

9. Visual Design

NewsHub uses a clean editorial design inspired by online news platforms.

The visual design includes:

- Navy navigation styling.
- White article cards and content areas.
- Gold accent colours for buttons and links.
- Readable typography.
- Consistent spacing and alignment.
- Responsive CSS styling.

The design prioritises readability, consistency and ease of navigation.

10. Conclusion

The NewsHub interface provides a consistent experience for readers, journalists and editors.

Its pages support the main application workflows, including reading approved news, managing articles and newsletters, reviewing submitted content and managing subscriptions.

The interface works alongside Django's authentication and permission controls to ensure users can access functionality appropriate to their roles.