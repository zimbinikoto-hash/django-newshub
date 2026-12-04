REST API Reference
==================

NewsHub provides REST API endpoints through Django REST Framework.

Authentication
--------------

The API uses token-based authentication.

Users can obtain an authentication token through:

.. code-block:: text

   /api/token/

API Endpoints
-------------

Articles
~~~~~~~~

.. code-block:: text

   GET /api/articles/
   GET /api/articles/<pk>/
   GET /api/articles/subscribed/

Newsletters
~~~~~~~~~~~

.. code-block:: text

   GET /api/newsletters/
   GET /api/newsletters/<pk>/

Publishers
~~~~~~~~~~

.. code-block:: text

   GET /api/publishers/

Approved Articles
~~~~~~~~~~~~~~~~~

.. code-block:: text

   GET /api/approved/

Permissions
-----------

The API applies role-based permissions to control access to resources.

The permission classes include:

* ``IsReader``
* ``IsEditor``
* ``IsEditorOrJournalistAuthor``

These permissions help ensure that users can only access operations
allowed by their assigned roles.