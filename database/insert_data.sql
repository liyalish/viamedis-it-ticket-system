-- Test data for Internal IT Support Ticket System
-- All data is fictional and used only for the prototype

TRUNCATE TABLE ticket_history, ticket_comments, tickets, employees, it_staff, systems, departments
RESTART IDENTITY CASCADE;

INSERT INTO departments (department_name, description) VALUES
('Reception', 'Patient registration and appointment scheduling'),
('Call Center', 'Phone calls and remote communication with patients'),
('Laboratory', 'Laboratory tests and analysis processing'),
('Therapy Department', 'General practitioners and patient consultations'),
('Administration', 'Administrative and management staff'),
('Finance Department', 'Billing, payments, and financial documentation'),
('IT Department', 'Technical support and information systems management');

INSERT INTO employees (full_name, position, department_id, email) VALUES
('Employee A', 'Receptionist', 1, 'employee.a@viamedis.local'),
('Employee B', 'Call Center Operator', 2, 'employee.b@viamedis.local'),
('Employee C', 'Laboratory Assistant', 3, 'employee.c@viamedis.local'),
('Employee D', 'General Practitioner', 4, 'employee.d@viamedis.local'),
('Employee E', 'Administrator', 5, 'employee.e@viamedis.local'),
('Employee F', 'Accountant', 6, 'employee.f@viamedis.local'),
('Employee G', 'Nurse', 4, 'employee.g@viamedis.local');

INSERT INTO it_staff (full_name, position, email) VALUES
('IT Specialist A', 'System Administrator', 'it.a@viamedis.local'),
('IT Specialist B', 'Database Support Specialist', 'it.b@viamedis.local'),
('IT Specialist C', 'Network Support Engineer', 'it.c@viamedis.local');

INSERT INTO systems (system_name, system_type, description) VALUES
('DamuMed', 'Medical Information System', 'System used for medical records and appointment-related workflows'),
('KMIS', 'Medical Information System', 'Clinical medical information system used by medical staff'),
('Okgun', 'Medical Software', 'Software used in medical center operations'),
('Netro Care', 'Medical Software', 'Healthcare-related system used by staff'),
('Network Drive', 'File Storage', 'Shared network folders and internal files'),
('Remote Access', 'Infrastructure', 'Remote access to internal resources and systems'),
('IP Telephony', 'Communication System', 'Internal and external phone communication system');

INSERT INTO tickets
(title, description, status, priority, employee_id, department_id, system_id, assigned_to, created_at, updated_at, resolved_at)
VALUES
('DamuMed login issue', 'Employee cannot log in to DamuMed during patient registration.', 'Closed', 'High', 1, 1, 1, 2, CURRENT_TIMESTAMP - INTERVAL '15 days', CURRENT_TIMESTAMP - INTERVAL '14 days', CURRENT_TIMESTAMP - INTERVAL '14 days'),

('No access to network drive', 'Reception department cannot open shared folder with internal documents.', 'Resolved', 'Medium', 1, 1, 5, 3, CURRENT_TIMESTAMP - INTERVAL '14 days', CURRENT_TIMESTAMP - INTERVAL '13 days', CURRENT_TIMESTAMP - INTERVAL '13 days'),

('IP phone does not receive calls', 'Call center IP phone is not receiving incoming calls.', 'Closed', 'Critical', 2, 2, 7, 3, CURRENT_TIMESTAMP - INTERVAL '13 days', CURRENT_TIMESTAMP - INTERVAL '13 days', CURRENT_TIMESTAMP - INTERVAL '13 days'),

('KMIS freezes during appointment registration', 'KMIS becomes slow when doctor opens patient appointment module.', 'In Progress', 'High', 4, 4, 2, 2, CURRENT_TIMESTAMP - INTERVAL '12 days', CURRENT_TIMESTAMP - INTERVAL '11 days', NULL),

('Remote access request', 'Administration employee needs remote access to internal network drive.', 'Closed', 'Medium', 5, 5, 6, 1, CURRENT_TIMESTAMP - INTERVAL '11 days', CURRENT_TIMESTAMP - INTERVAL '10 days', CURRENT_TIMESTAMP - INTERVAL '10 days'),

('Netro Care connection problem', 'Netro Care system is not connecting from laboratory workstation.', 'Resolved', 'High', 3, 3, 4, 1, CURRENT_TIMESTAMP - INTERVAL '10 days', CURRENT_TIMESTAMP - INTERVAL '9 days', CURRENT_TIMESTAMP - INTERVAL '9 days'),

('Okgun system error', 'Okgun shows error message when opening daily records.', 'Open', 'Medium', 6, 6, 3, NULL, CURRENT_TIMESTAMP - INTERVAL '9 days', CURRENT_TIMESTAMP - INTERVAL '9 days', NULL),

('Network drive permission issue', 'Finance department needs access to shared reports folder.', 'Closed', 'Low', 6, 6, 5, 3, CURRENT_TIMESTAMP - INTERVAL '8 days', CURRENT_TIMESTAMP - INTERVAL '7 days', CURRENT_TIMESTAMP - INTERVAL '7 days'),

('DamuMed slow performance', 'DamuMed loads slowly during morning hours.', 'In Progress', 'High', 1, 1, 1, 2, CURRENT_TIMESTAMP - INTERVAL '8 days', CURRENT_TIMESTAMP - INTERVAL '7 days', NULL),

('IP telephony configuration request', 'New call center workstation requires IP phone configuration.', 'Resolved', 'Medium', 2, 2, 7, 3, CURRENT_TIMESTAMP - INTERVAL '7 days', CURRENT_TIMESTAMP - INTERVAL '6 days', CURRENT_TIMESTAMP - INTERVAL '6 days'),

('KMIS access problem', 'Nurse cannot access KMIS using existing account.', 'Closed', 'High', 7, 4, 2, 2, CURRENT_TIMESTAMP - INTERVAL '6 days', CURRENT_TIMESTAMP - INTERVAL '5 days', CURRENT_TIMESTAMP - INTERVAL '5 days'),

('Remote access password reset', 'Administrator forgot remote access password.', 'Closed', 'Medium', 5, 5, 6, 1, CURRENT_TIMESTAMP - INTERVAL '6 days', CURRENT_TIMESTAMP - INTERVAL '6 days', CURRENT_TIMESTAMP - INTERVAL '6 days'),

('Network drive unavailable', 'Shared folders are unavailable on one workstation.', 'In Progress', 'High', 3, 3, 5, 3, CURRENT_TIMESTAMP - INTERVAL '5 days', CURRENT_TIMESTAMP - INTERVAL '4 days', NULL),

('DamuMed account activation', 'New employee requires DamuMed account activation.', 'Resolved', 'Medium', 5, 5, 1, 2, CURRENT_TIMESTAMP - INTERVAL '5 days', CURRENT_TIMESTAMP - INTERVAL '4 days', CURRENT_TIMESTAMP - INTERVAL '4 days'),

('IP phone audio issue', 'Doctor can receive calls but audio is not clear.', 'Open', 'Medium', 4, 4, 7, NULL, CURRENT_TIMESTAMP - INTERVAL '4 days', CURRENT_TIMESTAMP - INTERVAL '4 days', NULL),

('Okgun user role update', 'User role in Okgun must be updated for finance operations.', 'Resolved', 'Low', 6, 6, 3, 1, CURRENT_TIMESTAMP - INTERVAL '4 days', CURRENT_TIMESTAMP - INTERVAL '3 days', CURRENT_TIMESTAMP - INTERVAL '3 days'),

('Netro Care login reset', 'Laboratory employee requires password reset for Netro Care.', 'Closed', 'Medium', 3, 3, 4, 1, CURRENT_TIMESTAMP - INTERVAL '3 days', CURRENT_TIMESTAMP - INTERVAL '3 days', CURRENT_TIMESTAMP - INTERVAL '3 days'),

('KMIS module loading error', 'Therapy department reports that KMIS module does not load properly.', 'In Progress', 'Critical', 4, 4, 2, 2, CURRENT_TIMESTAMP - INTERVAL '3 days', CURRENT_TIMESTAMP - INTERVAL '2 days', NULL),

('Network drive mapping request', 'New workstation needs mapping to shared network folders.', 'Resolved', 'Medium', 1, 1, 5, 3, CURRENT_TIMESTAMP - INTERVAL '2 days', CURRENT_TIMESTAMP - INTERVAL '1 day', CURRENT_TIMESTAMP - INTERVAL '1 day'),

('Remote access connection timeout', 'Remote access connection drops after several minutes.', 'Open', 'High', 5, 5, 6, NULL, CURRENT_TIMESTAMP - INTERVAL '2 days', CURRENT_TIMESTAMP - INTERVAL '2 days', NULL),

('DamuMed duplicate record check', 'Staff requests assistance with checking duplicate appointment records.', 'Open', 'Low', 1, 1, 1, NULL, CURRENT_TIMESTAMP - INTERVAL '1 day', CURRENT_TIMESTAMP - INTERVAL '1 day', NULL),

('IP telephony line busy issue', 'Call center line is shown as busy even when no call is active.', 'In Progress', 'Critical', 2, 2, 7, 3, CURRENT_TIMESTAMP - INTERVAL '1 day', CURRENT_TIMESTAMP - INTERVAL '12 hours', NULL);

INSERT INTO ticket_comments (ticket_id, author_name, comment_text) VALUES
(1, 'IT Specialist B', 'User credentials were checked and access was restored.'),
(2, 'IT Specialist C', 'Network permissions were updated for the shared folder.'),
(3, 'IT Specialist C', 'IP phone settings were reconfigured.'),
(4, 'IT Specialist B', 'Issue is being checked with the KMIS module.'),
(5, 'IT Specialist A', 'Remote access was configured for the user.'),
(9, 'IT Specialist B', 'Performance issue is under monitoring.'),
(13, 'IT Specialist C', 'Network path and permissions are being checked.'),
(18, 'IT Specialist B', 'Critical KMIS issue is being investigated.'),
(20, 'IT Specialist A', 'Remote access timeout logs are being reviewed.'),
(22, 'IT Specialist C', 'Telephony line status is being checked.');

INSERT INTO ticket_history (ticket_id, old_status, new_status, changed_by) VALUES
(1, NULL, 'Open', 'Employee A'),
(1, 'Open', 'In Progress', 'IT Specialist B'),
(1, 'In Progress', 'Closed', 'IT Specialist B'),

(2, NULL, 'Open', 'Employee A'),
(2, 'Open', 'Resolved', 'IT Specialist C'),

(3, NULL, 'Open', 'Employee B'),
(3, 'Open', 'In Progress', 'IT Specialist C'),
(3, 'In Progress', 'Closed', 'IT Specialist C'),

(4, NULL, 'Open', 'Employee D'),
(4, 'Open', 'In Progress', 'IT Specialist B'),

(5, NULL, 'Open', 'Employee E'),
(5, 'Open', 'Closed', 'IT Specialist A'),

(18, NULL, 'Open', 'Employee D'),
(18, 'Open', 'In Progress', 'IT Specialist B'),

(22, NULL, 'Open', 'Employee B'),
(22, 'Open', 'In Progress', 'IT Specialist C');