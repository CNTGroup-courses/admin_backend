create table admins(
    admin_id serial primary key,
    admin_login varchar(255) not null ,
    admin_password_hash varchar(255) not null ,
    is_active_admin bit default 1,
    admin_birth_date timestamp,
    created_at timestamp default NOW()
);

create table admins_sessions(
    admin_session_id varchar(255) unique,
    admin_id bigint unsigned not null,
    expires_at timestamp,
    foreign key (admin_id) references admins (admin_id),
    primary key (admin_session_id, admin_id)
);

INSERT INTO admins (admin_id,
                    admin_login,
                    admin_password_hash,
                    is_active_admin,
                    admin_birth_date,
                    created_at)
VALUES (5,
        'superadmin',
        '$argon2id$v=19$m=65536,t=3,p=4$Oe0FMI5nPjha0FaapaLP9g$Lr+swBkB2aRclWvd98n4DDSthIKO+zrumUvIN6fgLSA',
        true,
        '2026-02-25',
        '2026-02-25 08:45:06'
       );
/*
superadmin
test25022026
*/