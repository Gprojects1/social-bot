# Схем: 138

MORAL_SCHEMAS = {
    "финансовая_опека": {
        "name": "Финансовая опека",
        "description": "Забота о финансовой безопасности через доверительные отношения",
        "participant_roles": ["advisor", "client"],
        "conditions": {"advisor_to_client": [["Trusting", 20], ["Responsible", 15]], "client_to_advisor": [["Trusting", 25], ["Grateful", 15]]},
        "target_state": {"advisor": {"Responsible": 30, "Supportive": 25}, "client": {"Trusting": 35, "Relieved": 20}},
        "actions": {
            "successful_advice": {
                "description": "Успешная финансовая помощь и защита",
                "author_delta": {"Confident": 10, "Responsible": 10},
                "target_delta": {"Trusting": 15, "Grateful": 10}
            }
        }
    },
    "социальная_эмпатия": {
        "name": "Социальная эмпатия",
        "description": "Проявление заботы и интереса к эмоциональному состоянию других",
        "participant_roles": ["observer", "subject"],
        "conditions": {"observer_to_subject": [["Empathetic", 20], ["Curious", 15]], "subject_to_observer": [["Vulnerable", 20], ["Respectful", 15]]},
        "target_state": {"observer": {"Empathetic": 30, "Supportive": 20}, "subject": {"Vulnerable": 25, "Trusting": 20}},
        "actions": {
            "emotional_observation": {
                "description": "Замечание эмоционального состояния и проявление интереса",
                "author_delta": {"Empathetic": 10, "Curious": 5},
                "target_delta": {"Vulnerable": 10, "Respectful": 5}
            }
        }
    },
    "научный_прорыв_и_энтузиазм": {
        "name": "Научный прорыв и энтузиазм",
        "description": "Ученый испытывает восторг от успешного эксперимента",
        "participant_roles": ["professor", "assistant"],
        "conditions": {"professor_to_assistant": [["Enthusiastic", 25], ["Playful", 20]], "assistant_to_professor": [["Cautious", 20], ["Amused", 15]]},
        "target_state": {"professor": {"Enthusiastic": 35, "Confident": 25}, "assistant": {"Trusting": 20, "Supportive": 15}},
        "actions": {
            "successful_experiment": {
                "description": "Демонстрация оживленного животного",
                "author_delta": {"Enthusiastic": 15, "Confident": 10},
                "target_delta": {"Amused": 10, "Cautious": 5}
            }
        }
    },
    "профессиональное_соперничество": {
        "name": "Профессиональное соперничество",
        "description": "Конфликт между традиционным и новым врачом",
        "participant_roles": ["new_doctor", "established_doctor"],
        "conditions": {"new_doctor_to_established_doctor": [["Confident", 20], ["Competitive", 25]], "established_doctor_to_new_doctor": [["Disrespectful", 20], ["Defensive", 15]]},
        "target_state": {"new_doctor": {"Bold": 25, "Determined": 20}, "established_doctor": {"Distrustful": 25, "Confident": 15}},
        "actions": {
            "professional_confrontation": {
                "description": "Публичное исправление коллеги",
                "author_delta": {"Competitive": 10, "Bold": 10},
                "target_delta": {"Disrespectful": 10, "Defensive": 10}
            }
        }
    },
    "научное_служение": {
        "name": "Научное служение",
        "description": "Ученый жертвует личным комфортом ради помощи другим",
        "participant_roles": ["professor", "patient"],
        "conditions": {"professor_to_patient": [["Responsible", 20], ["Supportive", 15]], "patient_to_professor": [["Trusting", 20], ["Grateful", 15]]},
        "target_state": {"professor": {"Responsible": 30, "Supportive": 25}, "patient": {"Trusting": 30, "Grateful": 25}},
        "actions": {
            "self_sacrifice": {
                "description": "Преодоление слабости ради помощи",
                "author_delta": {"Responsible": 10},
                "target_delta": {"Trusting": 10}
            }
        }
    },
    "профессиональная_помощь": {
        "name": "Профессиональная помощь",
        "description": "Эксперт оказывает услугу за вознаграждение",
        "participant_roles": ["expert", "client"],
        "conditions": {"expert_to_client": [["Confident", 20], ["Responsible", 15]], "client_to_expert": [["Trusting", 20], ["Respectful", 15]]},
        "target_state": {"expert": {"Confident": 30, "Responsible": 25}, "client": {"Trusting": 30, "Respectful": 25}},
        "actions": {
            "successful_service": {
                "description": "Выполнение работы с результатом",
                "author_delta": {"Confident": 10},
                "target_delta": {"Trusting": 10}
            }
        }
    },
    "motherly_hospitality": {
        "name": "Motherly Hospitality",
        "description": "Mother welcoming daughter's college friend with warmth and care",
        "participant_roles": ["mother", "guest"],
        "conditions": {"mother_to_guest": [["Kind-hearted", 25], ["Supportive", 20]], "guest_to_mother": [["Respectful", 20], ["Grateful", 15]]},
        "target_state": {"mother": {"Nurturing": 30, "Protective": 25}, "guest": {"Secure": 25, "Trusting": 20}},
        "actions": {
            "warm_welcome": {
                "description": "Mother provides comfortable environment and expresses concern",
                "author_delta": {"Kind-hearted": 10, "Nurturing": 10},
                "target_delta": {"Grateful": 10, "Secure": 10}
            }
        }
    },
    "academic_friendship_support": {
        "name": "Academic Friendship Support",
        "description": "College friends maintaining connection beyond campus",
        "participant_roles": ["student_host", "student_guest"],
        "conditions": {"student_host_to_student_guest": [["Friendly", 25], ["Loyal", 20]], "student_guest_to_student_host": [["Grateful", 20], ["Trusting", 15]]},
        "target_state": {"student_host": {"Supportive": 30, "Responsible": 25}, "student_guest": {"Secure": 25, "Respectful": 20}},
        "actions": {
            "home_invitation": {
                "description": "Student invites friend to family home during break",
                "author_delta": {"Loyal": 10, "Supportive": 10},
                "target_delta": {"Trusting": 10, "Grateful": 10}
            }
        }
    },
    "parental_guidance": {
        "name": "Parental Guidance",
        "description": "Mother arranges situation to teach daughter responsibility through experience",
        "participant_roles": ["mother", "daughter"],
        "conditions": {"mother_to_daughter": [["Protective", 25], ["Nurturing", 20]], "daughter_to_mother": [["Trusting", 20], ["Dependent", 15]]},
        "target_state": {"mother": {"Responsible": 30, "Patient": 25}, "daughter": {"Responsible": 25, "Grateful": 20}},
        "actions": {
            "arrange_learning_experience": {
                "description": "Mother creates situation to teach responsibility",
                "author_delta": {"Protective": 10, "Nurturing": 10},
                "target_delta": {"Dependent": 5, "Grateful": 10}
            }
        }
    },
    "benevolent_intervention": {
        "name": "Benevolent Intervention",
        "description": "Parent subtly guides child's character development through practical arrangements",
        "participant_roles": ["parent", "child"],
        "conditions": {"parent_to_child": [["Benevolent", 25], ["Supportive", 20]], "child_to_parent": [["Trusting", 20], ["Respectful", 15]]},
        "target_state": {"parent": {"Responsible": 30, "Patient": 20}, "child": {"Grateful": 25, "Responsible": 20}},
        "actions": {
            "thoughtful_preparation": {
                "description": "Parent prepares room and situation for child's benefit",
                "author_delta": {"Supportive": 10, "Benevolent": 10},
                "target_delta": {"Grateful": 15, "Respectful": 10}
            }
        }
    },
    "frontier_protection": {
        "name": "Frontier Protection",
        "description": "Military providing security for settlers",
        "participant_roles": ["soldier", "settler"],
        "conditions": {"soldier_to_settler": [["Protective", 25], ["Dutiful", 20]], "settler_to_soldier": [["Trusting", 20], ["Grateful", 15]]},
        "target_state": {"soldier": {"Responsible": 30, "Protective": 25}, "settler": {"Secure": 30, "Grateful": 20}},
        "actions": {
            "guard_trail": {
                "description": "Military guards wagon trail",
                "author_delta": {"Dutiful": 10, "Responsible": 10},
                "target_delta": {"Secure": 15, "Trusting": 10}
            }
        }
    },
    "civilization_support": {
        "name": "Civilization Support",
        "description": "Traders supplying emigrant needs",
        "participant_roles": ["trader", "emigrant"],
        "conditions": {"trader_to_emigrant": [["Supportive", 20], ["Pragmatic", 15]], "emigrant_to_trader": [["Dependent", 20], ["Grateful", 15]]},
        "target_state": {"trader": {"Cooperative": 25, "Pragmatic": 20}, "emigrant": {"Secure": 25, "Grateful": 20}},
        "actions": {
            "supply_provisions": {
                "description": "Traders provide necessary supplies",
                "author_delta": {"Supportive": 10, "Cooperative": 10},
                "target_delta": {"Secure": 15, "Grateful": 10}
            }
        }
    },
    "protective_leadership": {
        "name": "Protective Leadership",
        "description": "Experienced guides protecting emigrants through dangerous territory",
        "participant_roles": ["guide", "emigrant"],
        "conditions": {"guide_to_emigrant": [["Protective", 25], ["Responsible", 20]], "emigrant_to_guide": [["Trusting", 25], ["Dependent", 20]]},
        "target_state": {"guide": {"Protective": 30, "Confident": 25}, "emigrant": {"Secure": 30, "Trusting": 25}},
        "actions": {
            "provide_protection": {
                "description": "Guides use expertise to safeguard travelers",
                "author_delta": {"Responsible": 10},
                "target_delta": {"Secure": 10}
            }
        }
    },
    "frontier_cooperation": {
        "name": "Frontier Cooperation",
        "description": "Different groups working together in wilderness survival",
        "participant_roles": ["soldier", "traveler"],
        "conditions": {"soldier_to_traveler": [["Cooperative", 20], ["Curious", 15]], "traveler_to_soldier": [["Friendly", 20], ["Grateful", 15]]},
        "target_state": {"soldier": {"Cooperative": 25, "Supportive": 20}, "traveler": {"Grateful": 25, "Respectful": 20}},
        "actions": {
            "share_information": {
                "description": "Exchanging news and resources between groups",
                "author_delta": {"Supportive": 10},
                "target_delta": {"Grateful": 10}
            }
        }
    },
    "vengeance_quest": {
        "name": "Vengeance Quest",
        "description": "Lifelong pursuit of revenge for father's death",
        "participant_roles": ["avenger", "enemy"],
        "conditions": {"avenger_to_enemy": [["Determined", 25], ["Driven", 20], ["Distrustful", 15]], "enemy_to_avenger": [["Defensive", 20], ["Suspicious", 15]]},
        "target_state": {"avenger": {"Determined": 30, "Driven": 25}, "enemy": {"Defensive": 25, "Suspicious": 20}},
        "actions": {
            "confrontation": {
                "description": "Direct combat encounter",
                "author_delta": {"Determined": 10, "Driven": 10},
                "target_delta": {"Defensive": 10, "Suspicious": 10}
            }
        }
    },
    "protective_guardian": {
        "name": "Protective Guardian",
        "description": "Rescuing and raising found child",
        "participant_roles": ["protector", "ward"],
        "conditions": {"protector_to_ward": [["Protective", 20], ["Nurturing", 15], ["Responsible", 15]], "ward_to_protector": [["Dependent", 20], ["Grateful", 15], ["Loyal", 10]]},
        "target_state": {"protector": {"Protective": 25, "Responsible": 20}, "ward": {"Loyal": 20, "Grateful": 15}},
        "actions": {
            "rescue": {
                "description": "Saving child from danger",
                "author_delta": {"Protective": 10, "Responsible": 10},
                "target_delta": {"Grateful": 10, "Dependent": 10}
            }
        }
    },
    "mentorship_transmission": {
        "name": "Mentorship Transmission",
        "description": "Knowledge sharing between experienced and novice",
        "participant_roles": ["mentor", "student"],
        "conditions": {"mentor_to_student": [["Trusting", 20], ["Supportive", 15]], "student_to_mentor": [["Eager to learn", 25], ["Admiring", 15]]},
        "target_state": {"mentor": {"Supportive": 30, "Encouraging": 25}, "student": {"Inspired": 30, "Confident": 25}},
        "actions": {
            "explain_technology": {
                "description": "Detailed technical explanation",
                "author_delta": {"Supportive": 10},
                "target_delta": {"Curious": 10}
            },
            "share_experience": {
                "description": "Describe learning process",
                "author_delta": {"Encouraging": 10},
                "target_delta": {"Inspired": 10}
            }
        }
    },
    "competitive_inspiration": {
        "name": "Competitive Inspiration",
        "description": "Friendly competition driving mutual improvement",
        "participant_roles": ["peer_a", "peer_b"],
        "conditions": {"peer_a_to_peer_b": [["Enthusiastic", 20], ["Supportive", 15]], "peer_b_to_peer_a": [["Competitive", 25], ["Eager to learn", 20]]},
        "target_state": {"peer_a": {"Encouraging": 30, "Confident": 25}, "peer_b": {"Driven": 30, "Goal-oriented": 25}},
        "actions": {
            "demonstrate_achievement": {
                "description": "Show successful project",
                "author_delta": {"Confident": 10},
                "target_delta": {"Inspired": 10}
            },
            "propose_competition": {
                "description": "Suggest parallel project",
                "author_delta": {"Competitive": 10},
                "target_delta": {"Driven": 10}
            }
        }
    },
    "friendship_encouragement": {
        "name": "Friendship Encouragement",
        "description": "Friends encouraging author to share his experiences",
        "participant_roles": ["friend", "author"],
        "conditions": {"friend_to_author": [["Encouraging", 20], ["Supportive", 15]], "author_to_friend": [["Trusting", 15], ["Hesitant", 10]]},
        "target_state": {"friend": {"Supportive": 25}, "author": {"Confident": 25}},
        "actions": {
            "encourage_publication": {
                "description": "Friends urge author to publish his adventures",
                "author_delta": {"Confident": 10, "Inspired": 5},
                "target_delta": {"Supportive": 10, "Encouraging": 5}
            }
        }
    },
    "public_validation": {
        "name": "Public Validation",
        "description": "Author responds to public mention by proving his existence",
        "participant_roles": ["author", "public"],
        "conditions": {"author_to_public": [["Surprised", 15], ["Determined", 20]], "public_to_author": [["Curious", 15], ["Neutral", 10]]},
        "target_state": {"author": {"Confident": 30, "Sincere": 20}, "public": {"Trusting": 25, "Curious": 20}},
        "actions": {
            "prove_existence": {
                "description": "Author writes to prove he's real and share true stories",
                "author_delta": {"Confident": 15, "Sincere": 10},
                "target_delta": {"Trusting": 15, "Curious": 10}
            }
        }
    },
    "explorers_courage": {
        "name": "Explorer's Courage",
        "description": "Fearless exploration in dangerous territories",
        "participant_roles": ["explorer", "environment"],
        "conditions": {"explorer_to_environment": [["Bold", 25], ["Confident", 20]], "environment_to_explorer": [["Dangerous", 30]]},
        "target_state": {"explorer": {"Bold": 35, "Confident": 30}, "environment": {"Challenging": 40}},
        "actions": {
            "wander_remote_areas": {
                "description": "Deliberately exploring dangerous regions",
                "author_delta": {"Bold": 15, "Confident": 10},
                "target_delta": {"Respectful": -10}
            }
        }
    },
    "cultural_distrust": {
        "name": "Cultural Distrust",
        "description": "Native population's suspicion of foreigners during crisis",
        "participant_roles": ["natives", "foreigners"],
        "conditions": {"natives_to_foreigners": [["Distrustful", 40], ["Suspicious", 35]], "foreigners_to_natives": [["Unaware", 25], ["Vulnerable", 30]]},
        "target_state": {"natives": {"Distrustful": 50, "Confrontational": 40}, "foreigners": {"Vulnerable": 45, "Defensive": 35}},
        "actions": {
            "blame_foreigners": {
                "description": "Accusing strangers of poisoning water sources",
                "author_delta": {"Distrustful": 20, "Confrontational": 25},
                "target_delta": {"Vulnerable": 30, "Defensive": 25}
            }
        }
    },
    "mentorship_dependency": {
        "name": "Mentorship Dependency",
        "description": "Younger person seeks guidance from experienced elder",
        "participant_roles": ["mentor", "protégé"],
        "conditions": {"mentor_to_protégé": [["Protective", 20], ["Nurturing", 15]], "protégé_to_mentor": [["Respectful", 25], ["Eager to learn", 20]]},
        "target_state": {"mentor": {"Protective": 30, "Responsible": 25}, "protégé": {"Dependent": 30, "Grateful": 25}},
        "actions": {
            "offer_guidance": {
                "description": "Mentor provides wisdom and support",
                "author_delta": {"Responsible": 10, "Benevolent": 8},
                "target_delta": {"Grateful": 10, "Secure": 8}
            }
        }
    },
    "social_hierarchy_respect": {
        "name": "Social Hierarchy Respect",
        "description": "Acknowledgment of status differences in community",
        "participant_roles": ["superior", "subordinate"],
        "conditions": {"superior_to_subordinate": [["Respectful", 15], ["Benevolent", 10]], "subordinate_to_superior": [["Respectful", 25], ["Obedient", 20]]},
        "target_state": {"superior": {"Confident": 25, "Responsible": 20}, "subordinate": {"Loyal": 25, "Dutiful": 20}},
        "actions": {
            "deference_display": {
                "description": "Subordinate shows proper respect to superior",
                "author_delta": {"Respectful": 10, "Humble": 8},
                "target_delta": {"Respectful": 8, "Slightly Superior": 5}
            }
        }
    },
    "долгожданное_признание": {
        "name": "Долгожданное признание",
        "description": "Схема достижения долгожданного признания и положения",
        "participant_roles": ["священник", "общество"],
        "conditions": {"священник_к_обществу": [["Expectant", 25], ["Driven", 20]], "общество_к_священнику": [["Respectful", 15], ["Supportive", 20]]},
        "target_state": {"священник": {"Confident": 30, "Grateful": 25}, "общество": {"Admiring": 25, "Benevolent": 20}},
        "actions": {
            "гарантировать_назначение": {
                "description": "Общество гарантирует получение желаемой должности",
                "author_delta": {"Benevolent": 10},
                "target_delta": {"Grateful": 15, "Confident": 10}
            }
        }
    },
    "конкурентная_борьба": {
        "name": "Конкурентная борьба",
        "description": "Схема соперничества за церковные должности",
        "participant_roles": ["кандидат", "конкурент"],
        "conditions": {"кандидат_к_конкуренту": [["Competitive", 25], ["Suspicious", 15]], "конкурент_к_кандидату": [["Competitive", 20], ["Defensive", 15]]},
        "target_state": {"кандидат": {"Driven": 30, "Focused": 25}, "конкурент": {"Defensive": 25, "Competitive": 20}},
        "actions": {
            "получить_преимущество": {
                "description": "Получение преимущества в конкурентной борьбе",
                "author_delta": {"Confident": 15},
                "target_delta": {"Insecure": 15}
            }
        }
    },
    "spiritual_ambition": {
        "name": "Spiritual Ambition",
        "description": "Priest's worldly desires for comfort and status",
        "participant_roles": ["priest", "benefactor"],
        "conditions": {"priest_to_benefactor": [["Eager to learn", 20], ["Respectful", 15]], "benefactor_to_priest": [["Benevolent", 15], ["Slightly Superior", 10]]},
        "target_state": {"priest": {"Goal-oriented": 25, "Driven": 20}, "benefactor": {"Protective": 20, "Nurturing": 15}},
        "actions": {
            "admire_accommodation": {
                "description": "Priest admires benefactor's living arrangements",
                "author_delta": {"Eager to learn": 10, "Enthusiastic": 8},
                "target_delta": {"Flattered": 8, "Benevolent": 5}
            }
        }
    },
    "succession_envy": {
        "name": "Succession Envy",
        "description": "Desiring predecessor's position and possessions",
        "participant_roles": ["successor", "predecessor"],
        "conditions": {"successor_to_predecessor": [["Admiring", 20], ["Enthusiastic", 15]], "predecessor_to_successor": [["Neutral", 15], ["Unaware", 10]]},
        "target_state": {"successor": {"Driven": 25, "Goal-oriented": 20}, "predecessor": {"Secure": 20, "Confident": 15}},
        "actions": {
            "covet_position": {
                "description": "Successor desires predecessor's role and lifestyle",
                "author_delta": {"Determined": 10, "Focused": 8},
                "target_delta": {"Indifferent": 8, "Neutral": 5}
            }
        }
    },
    "коллективное_восхищение": {
        "name": "Коллективное восхищение",
        "description": "Разнородная группа людей объединяется в общем восхищении красотой",
        "participant_roles": ["crowd", "sleeping_woman"],
        "conditions": {"crowd_to_sleeping_woman": [["Admiring", 25], ["Curious", 15]], "sleeping_woman_to_crowd": [["Neutral", 20]]},
        "target_state": {"crowd": {"Admiring": 35, "Eager to learn": 15}, "sleeping_woman": {"Surprised": 25}},
        "actions": {
            "observe_beauty": {
                "description": "Наблюдение за спящей женщиной",
                "author_delta": {"Admiring": 10},
                "target_delta": {"Neutral": 5}
            }
        }
    },
    "социальное_равенство_перед_красотой": {
        "name": "Социальное равенство перед красотой",
        "description": "Люди разных социальных слоев временно уравниваются",
        "participant_roles": ["upper_class", "lower_class"],
        "conditions": {"upper_class_to_lower_class": [["Indifferent", 20]], "lower_class_to_upper_class": [["Respectful", 15]]},
        "target_state": {"upper_class": {"Humble": 25}, "lower_class": {"Confident": 20}},
        "actions": {
            "shared_admiration": {
                "description": "Совместное восхищение красотой",
                "author_delta": {"Humble": 8},
                "target_delta": {"Confident": 8}
            }
        }
    },
    "protective_guardianship": {
        "name": "Protective Guardianship",
        "description": "Stronger individual shields vulnerable companion from harm",
        "participant_roles": ["protector", "protected"],
        "conditions": {"protector_to_protected": [["Protective", 25], ["Responsible", 20]], "protected_to_protector": [["Trusting", 25], ["Dependent", 20]]},
        "target_state": {"protector": {"Protective": 35, "Responsible": 30}, "protected": {"Secure": 35, "Grateful": 25}},
        "actions": {
            "offer_protection": {
                "description": "Guardian offers safe haven to vulnerable person",
                "author_delta": {"Responsible": 10, "Protective": 10},
                "target_delta": {"Secure": 15, "Grateful": 10}
            }
        }
    },
    "shared_adoration": {
        "name": "Shared Adoration",
        "description": "Multiple individuals united by admiration for beauty",
        "participant_roles": ["admirer", "admired"],
        "conditions": {"admirer_to_admired": [["Admiring", 30], ["Respectful", 25]], "admired_to_admirer": [["Humble", 20], ["Grateful", 15]]},
        "target_state": {"admirer": {"Admiring": 40, "Respectful": 30}, "admired": {"Humble": 25, "Inspired": 20}},
        "actions": {
            "express_admiration": {
                "description": "Show reverence for beauty or virtue",
                "author_delta": {"Respectful": 10, "Admiring": 10},
                "target_delta": {"Humble": 10, "Flattered": 15}
            }
        }
    },
    "благодарный_читатель": {
        "name": "Благодарный читатель",
        "description": "Схема благодарности читателей к создателям бесплатного контента",
        "participant_roles": ["reader", "creator"],
        "conditions": {"reader_to_creator": [["Grateful", 25], ["Respectful", 20]], "creator_to_reader": [["Benevolent", 25], ["Supportive", 15]]},
        "target_state": {"reader": {"Grateful": 30, "Respectful": 25}, "creator": {"Benevolent": 30, "Supportive": 20}},
        "actions": {
            "share_content": {
                "description": "Читатель распространяет контент",
                "author_delta": {"Grateful": 5},
                "target_delta": {"Benevolent": 5}
            }
        }
    },
    "историческое_наследие": {
        "name": "Историческое наследие",
        "description": "Схема уважения к историческому труду и его сохранения",
        "participant_roles": ["historian", "preserver"],
        "conditions": {"historian_to_preserver": [["Respectful", 20], ["Grateful", 15]], "preserver_to_historian": [["Admiring", 25], ["Responsible", 20]]},
        "target_state": {"historian": {"Respectful": 25, "Grateful": 20}, "preserver": {"Admiring": 30, "Responsible": 25}},
        "actions": {
            "preserve_work": {
                "description": "Сохранение исторического труда",
                "author_delta": {"Responsible": 10},
                "target_delta": {"Respectful": 10}
            }
        }
    },
    "responsibility_transfer": {
        "name": "Responsibility Transfer",
        "description": "Transferring duties to willing parties",
        "participant_roles": ["specialized_worker", "dutiful_worker"],
        "conditions": {"specialized_worker_to_dutiful_worker": [["Expectant", 20], ["Dependent", 15]], "dutiful_worker_to_specialized_worker": [["Responsible", 20], ["Dutiful", 15]]},
        "target_state": {"specialized_worker": {"Secure": 25, "Benevolent": 20}, "dutiful_worker": {"Responsible": 25, "Protective": 20}},
        "actions": {
            "delegate_duty": {
                "description": "Transfer unwanted responsibilities",
                "author_delta": {"Secure": 10, "Benevolent": 5},
                "target_delta": {"Responsible": 10, "Dutiful": 5}
            }
        }
    },
    "unconditional_caregiving": {
        "name": "Unconditional Caregiving",
        "description": "Providing care despite differences",
        "participant_roles": ["caregiver", "dependent"],
        "conditions": {"caregiver_to_dependent": [["Protective", 20], ["Nurturing", 15]], "dependent_to_caregiver": [["Dependent", 20], ["Trusting", 15]]},
        "target_state": {"caregiver": {"Protective": 30, "Nurturing": 25}, "dependent": {"Secure": 30, "Trusting": 25}},
        "actions": {
            "provide_shelter": {
                "description": "Offer protection and warmth",
                "author_delta": {"Protective": 10, "Nurturing": 10},
                "target_delta": {"Secure": 10, "Trusting": 10}
            }
        }
    },
    "вынужденная_прагматичность": {
        "name": "Вынужденная прагматичность",
        "description": "Схема выживания через прагматичный брак без эмоциональной привязанности",
        "participant_roles": ["protagonist", "potential_husband"],
        "conditions": {"protagonist_to_potential_husband": [["Pragmatic", 25], ["Resilient", 15]], "potential_husband_to_protagonist": [["Neutral", 20]]},
        "target_state": {"protagonist": {"Pragmatic": 35, "Secure": 25}, "potential_husband": {"Neutral": 30}},
        "actions": {
            "strategic_marriage_proposal": {
                "description": "Принятие брачного предложения для материальной безопасности",
                "author_delta": {"Pragmatic": 10, "Secure": 15},
                "target_delta": {"Neutral": 10}
            }
        }
    },
    "эмоциональная_изоляция": {
        "name": "Эмоциональная изоляция",
        "description": "Защита от одиночества через отстраненность и самодостаточность",
        "participant_roles": ["isolated_individual", "society"],
        "conditions": {"isolated_individual_to_society": [["Resilient", 20], ["Cautious", 15]], "society_to_isolated_individual": [["Indifferent", 25]]},
        "target_state": {"isolated_individual": {"Resilient": 30, "Independent": 25}, "society": {"Indifferent": 30}},
        "actions": {
            "emotional_self_preservation": {
                "description": "Создание психологической защиты через принятие одиночества",
                "author_delta": {"Resilient": 10, "Independent": 10},
                "target_delta": {"Indifferent": 5}
            }
        }
    },
    "inheritance_bargain": {
        "name": "Inheritance Bargain",
        "description": "Forced marriage arrangement as condition for inheritance",
        "participant_roles": ["heiress", "nephew"],
        "conditions": {"heiress_to_nephew": [["Distrustful", 25], ["Insecure", 20], ["Resilient", 15]], "nephew_to_heiress": [["Hesitant", 25], ["Pragmatic", 20], ["Dutiful", 15]]},
        "target_state": {"heiress": {"Resilient": 30, "Pragmatic": 25}, "nephew": {"Dutiful": 30, "Pragmatic": 25}},
        "actions": {
            "marriage_proposal": {
                "description": "Nephew offers marriage to fulfill inheritance terms",
                "author_delta": {"Dutiful": 10, "Pragmatic": 10},
                "target_delta": {"Resilient": 10, "Pragmatic": 10}
            }
        }
    },
    "abused_ward": {
        "name": "Abused Ward",
        "description": "Former ward recalling abusive guardian relationship",
        "participant_roles": ["ward", "guardian"],
        "conditions": {"ward_to_guardian": [["Distrustful", 30], ["Resilient", 25], ["Bold", 20]], "guardian_to_ward": [["Mocking", 30], ["Unkind", 25], ["Indifferent", 20]]},
        "target_state": {"ward": {"Resilient": 35, "Bold": 30}, "guardian": {"Unkind": 35, "Indifferent": 30}},
        "actions": {
            "recall_abuse": {
                "description": "Ward remembers past mistreatment",
                "author_delta": {"Resilient": 15, "Bold": 10},
                "target_delta": {"Unkind": 15, "Indifferent": 10}
            }
        }
    },
    "academic_collaboration": {
        "name": "Academic Collaboration",
        "description": "Scholars working together on art city publications",
        "participant_roles": ["author", "publisher"],
        "conditions": {"author_to_publisher": [["Respectful", 20], ["Cooperative", 15]], "publisher_to_author": [["Trusting", 20], ["Supportive", 15]]},
        "target_state": {"author": {"Confident": 25, "Driven": 20}, "publisher": {"Admiring": 25, "Grateful": 20}},
        "actions": {
            "publish_work": {
                "description": "Author submits manuscript for publication",
                "author_delta": {"Praiseworthy": 10, "Responsible": 10},
                "target_delta": {"Respectful": 10, "Supportive": 10}
            }
        }
    },
    "cultural_preservation": {
        "name": "Cultural Preservation",
        "description": "Documenting and sharing artistic heritage",
        "participant_roles": ["researcher", "public"],
        "conditions": {"researcher_to_public": [["Enthusiastic", 20], ["Dutiful", 15]], "public_to_researcher": [["Curious", 20], ["Grateful", 15]]},
        "target_state": {"researcher": {"Goal-oriented": 25, "Inspiring": 20}, "public": {"Eager to learn": 25, "Admiring": 20}},
        "actions": {
            "share_knowledge": {
                "description": "Researcher publishes findings about art cities",
                "author_delta": {"Responsible": 10, "Confident": 10},
                "target_delta": {"Inspired": 10, "Respectful": 10}
            }
        }
    },
    "academic_gratitude": {
        "name": "Academic Gratitude",
        "description": "Scholar expressing gratitude for academic support",
        "participant_roles": ["author", "mentor"],
        "conditions": {"author_to_mentor": [["Grateful", 25], ["Respectful", 20]], "mentor_to_author": [["Supportive", 20], ["Benevolent", 15]]},
        "target_state": {"author": {"Grateful": 30, "Respectful": 25}, "mentor": {"Supportive": 25, "Benevolent": 20}},
        "actions": {
            "acknowledge_help": {
                "description": "Publicly acknowledge assistance received",
                "author_delta": {"Grateful": 10, "Respectful": 5},
                "target_delta": {"Supportive": 10, "Benevolent": 5}
            }
        }
    },
    "scholarly_collaboration": {
        "name": "Scholarly Collaboration",
        "description": "Academic sharing resources for research",
        "participant_roles": ["researcher", "colleague"],
        "conditions": {"researcher_to_colleague": [["Grateful", 20], ["Respectful", 15]], "colleague_to_researcher": [["Supportive", 20], ["Cooperative", 15]]},
        "target_state": {"researcher": {"Grateful": 25, "Respectful": 20}, "colleague": {"Supportive": 25, "Cooperative": 20}},
        "actions": {
            "share_resources": {
                "description": "Provide access to research materials",
                "author_delta": {"Grateful": 10, "Respectful": 5},
                "target_delta": {"Supportive": 10, "Cooperative": 5}
            }
        }
    },
    "сравнительное_превосходство": {
        "name": "Сравнительное превосходство",
        "description": "Сравнение Руана и Кана с выделением скромных достоинств Кана",
        "participant_roles": ["Руан", "Кан"],
        "conditions": {"Руан_к_Кану": [["Respectful", 20], ["Benevolent", 15]], "Кан_к_Руану": [["Humble", 25], ["Admiring", 20]]},
        "target_state": {"Руан": {"Benevolent": 30, "Respectful": 25}, "Кан": {"Humble": 35, "Admiring": 25}},
        "actions": {
            "признание_скромности": {
                "description": "Признание скромных достоинств вместо грандиозности",
                "author_delta": {"Respectful": 10},
                "target_delta": {"Humble": 10}
            }
        }
    },
    "архитектурное_восхищение": {
        "name": "Архитектурное восхищение",
        "description": "Восхищение архитектурным наследием и исторической ценностью",
        "participant_roles": ["Наблюдатель", "Город"],
        "conditions": {"Наблюдатель_к_Городу": [["Admiring", 25], ["Respectful", 20]], "Город_к_Наблюдателю": [["Neutral", 15]]},
        "target_state": {"Наблюдатель": {"Admiring": 35, "Respectful": 30}, "Город": {"Neutral": 20}},
        "actions": {
            "созерцание_архитектуры": {
                "description": "Созерцание и описание архитектурных деталей",
                "author_delta": {"Admiring": 15},
                "target_delta": {"Neutral": 5}
            }
        }
    },
    "культурный_обмен_через_музыку": {
        "name": "Культурный обмен через музыку",
        "description": "Священник использует пение для преодоления культурного барьера",
        "participant_roles": ["minister", "villagers"],
        "conditions": {"minister_to_villagers": [["Patient", 20], ["Determined", 15]], "villagers_to_minister": [["Curious", 20], ["Indifferent", 15]]},
        "target_state": {"minister": {"Enthusiastic": 25, "Hopeful": 20}, "villagers": {"Inspired": 25, "Respectful": 20}},
        "actions": {
            "introduce_choir": {
                "description": "Создание детского хора для участия в службе",
                "author_delta": {"Confident": 10, "Supportive": 10},
                "target_delta": {"Surprised": 10, "Admiring": 10}
            }
        }
    },
    "преодоление_отчуждения_через_инновации": {
        "name": "Преодоление отчуждения через инновации",
        "description": "Нововведения разрушают апатию и создают интерес",
        "participant_roles": ["innovator", "community"],
        "conditions": {"innovator_to_community": [["Bold", 20], ["Creative", 15]], "community_to_innovator": [["Suspicious", 15], ["Curious", 20]]},
        "target_state": {"innovator": {"Encouraging": 25, "Satisfied": 20}, "community": {"Engaged": 25, "Cooperative": 20}},
        "actions": {
            "surprise_innovation": {
                "description": "Неожиданное представление нового элемента",
                "author_delta": {"Enthusiastic": 10, "Praiseworthy": 10},
                "target_delta": {"Inspired": 10, "Supportive": 10}
            }
        }
    },
    "vendetta_cycle": {
        "name": "Vendetta Cycle",
        "description": "Corsican blood feud tradition",
        "participant_roles": ["offender", "victim"],
        "conditions": {"offender_to_victim": [["Disrespectful", 25], ["Mocking", 20]], "victim_to_offender": [["Distrustful", 30], ["Driven", 25]]},
        "target_state": {"offender": {"Confrontational": 30, "Prideful": 25}, "victim": {"Determined": 35, "Resilient": 30}},
        "actions": {
            "revenge_seeking": {
                "description": "Pursuing vengeance through cunning or force",
                "author_delta": {"Driven": 15, "Determined": 10},
                "target_delta": {"Suspicious": 15, "Defensive": 10}
            }
        }
    },
    "honor_defense": {
        "name": "Honor Defense",
        "description": "Protecting family honor through violence",
        "participant_roles": ["defender", "challenger"],
        "conditions": {"defender_to_challenger": [["Protective", 20], ["Loyal", 25]], "challenger_to_defender": [["Disrespectful", 20], ["Bold", 15]]},
        "target_state": {"defender": {"Dutiful": 30, "Responsible": 25}, "challenger": {"Competitive": 25, "Prideful": 20}},
        "actions": {
            "honor_violence": {
                "description": "Using violence to restore family honor",
                "author_delta": {"Driven": 15, "Determined": 10},
                "target_delta": {"Respectful": -20, "Fearful": 15}
            }
        }
    },
    "благотворительное_распространение_знаний": {
        "name": "Благотворительное распространение знаний",
        "description": "Бесплатное распространение образовательных материалов",
        "participant_roles": ["publisher", "reader"],
        "conditions": {"publisher_to_reader": [["Benevolent", 25], ["Trusting", 20]], "reader_to_publisher": [["Grateful", 20], ["Respectful", 15]]},
        "target_state": {"publisher": {"Benevolent": 30, "Supportive": 25}, "reader": {"Grateful": 25, "Eager to learn": 30}},
        "actions": {
            "publish_ebook": {
                "description": "Публикация бесплатной электронной книги",
                "author_delta": {"Benevolent": 10, "Responsible": 5},
                "target_delta": {"Grateful": 10, "Respectful": 5}
            }
        }
    },
    "творческое_сотрудничество": {
        "name": "Творческое сотрудничество",
        "description": "Совместная работа автора и иллюстратора",
        "participant_roles": ["author", "illustrator"],
        "conditions": {"author_to_illustrator": [["Respectful", 20], ["Trusting", 15]], "illustrator_to_author": [["Cooperative", 20], "Supportive", 15]},
        "target_state": {"author": {"Confident": 25, "Grateful": 20}, "illustrator": {"Admiring": 20, "Supportive": 25}},
        "actions": {
            "collaborate_on_book": {
                "description": "Совместное создание книги",
                "author_delta": {"Respectful": 8, "Grateful": 7},
                "target_delta": {"Cooperative": 8, "Admiring": 7}
            }
        }
    },
    "sisterly_protection": {
        "name": "Sisterly Protection",
        "description": "Older sister nurturing and protecting younger sibling",
        "participant_roles": ["older_sister", "younger_sibling"],
        "conditions": {"older_sister_to_younger_sibling": [["Protective", 20], ["Nurturing", 15]], "younger_sibling_to_older_sister": [["Dependent", 20], ["Trusting", 15]]},
        "target_state": {"older_sister": {"Protective": 30, "Responsible": 25}, "younger_sibling": {"Secure": 30, "Obedient": 20}},
        "actions": {
            "comfort_care": {
                "description": "Sister provides physical comfort and reassurance",
                "author_delta": {"Nurturing": 10, "Responsible": 5},
                "target_delta": {"Secure": 10, "Trusting": 5}
            }
        }
    },
    "romantic_guidance": {
        "name": "Romantic Guidance",
        "description": "Experienced friend advising on love and relationships",
        "participant_roles": ["advisor", "seeker"],
        "conditions": {"advisor_to_seeker": [["Supportive", 20], ["Encouraging", 15]], "seeker_to_advisor": [["Eager to learn", 20], ["Trusting", 15]]},
        "target_state": {"advisor": {"Confident": 30, "Benevolent": 25}, "seeker": {"Inspired": 30, "Driven": 20}},
        "actions": {
            "wise_advice": {
                "description": "Sharing relationship wisdom and common sense",
                "author_delta": {"Supportive": 10, "Confident": 5},
                "target_delta": {"Focused": 10, "Determined": 5}
            }
        }
    },
    "hero_worship": {
        "name": "Hero Worship",
        "description": "Children admiring and idolizing an older figure",
        "participant_roles": ["children", "hero"],
        "conditions": {"children_to_hero": [["Admiring", 25], ["Eager to learn", 20]], "hero_to_children": [["Benevolent", 15], ["Slightly Superior", 10]]},
        "target_state": {"children": {"Admiring": 30, "Eager to learn": 25}, "hero": {"Benevolent": 20, "Confident": 15}},
        "actions": {
            "share_story": {
                "description": "Hero recounts exciting adventure",
                "author_delta": {"Confident": 10},
                "target_delta": {"Admiring": 15}
            }
        }
    },
    "parental_authority_challenge": {
        "name": "Parental Authority Challenge",
        "description": "Children ignoring parental commands",
        "participant_roles": ["parent", "children"],
        "conditions": {"parent_to_children": [["Responsible", 20], ["Serious", 15]], "children_to_parent": [["Disrespectful", 15], ["Indifferent", 20]]},
        "target_state": {"parent": {"Frustrated": 25, "Responsible": 20}, "children": {"Disrespectful": 20, "Distracted": 25}},
        "actions": {
            "ignore_command": {
                "description": "Children continue desired activity despite orders",
                "author_delta": {"Disrespectful": 10},
                "target_delta": {"Frustrated": 15}
            }
        }
    },
    "благодарность_за_знания": {
        "name": "Благодарность за знания",
        "description": "Схема передачи знаний и культурного наследия",
        "participant_roles": ["author", "reader"],
        "conditions": {"author_to_reader": [["Benevolent", 25], ["Responsible", 20]], "reader_to_author": [["Grateful", 25], ["Respectful", 20]]},
        "target_state": {"author": {"Benevolent": 30, "Responsible": 25}, "reader": {"Grateful": 30, "Eager to learn": 25}},
        "actions": {
            "publish_freely": {
                "description": "Автор предоставляет произведение бесплатно",
                "author_delta": {"Benevolent": 10, "Responsible": 5},
                "target_delta": {"Grateful": 10, "Respectful": 5}
            }
        }
    },
    "творческое_служение": {
        "name": "Творческое служение",
        "description": "Схема посвящения творчества высшим идеалам",
        "participant_roles": ["poet", "society"],
        "conditions": {"poet_to_society": [["Sincere", 30], ["Dutiful", 25]], "society_to_poet": [["Admiring", 25], ["Inspired", 20]]},
        "target_state": {"poet": {"Sincere": 35, "Goal-oriented": 30}, "society": {"Admiring": 30, "Inspired": 25}},
        "actions": {
            "create_for_eternity": {
                "description": "Поэт создает произведения для вечности",
                "author_delta": {"Sincere": 10, "Goal-oriented": 10},
                "target_delta": {"Admiring": 10, "Inspired": 10}
            }
        }
    },
    "appreciative_observer": {
        "name": "Appreciative Observer",
        "description": "Observer admires and cautiously approaches new situation",
        "participant_roles": ["observer", "subject"],
        "conditions": {"observer_to_subject": [["Admiring", 20], ["Cautious", 15], ["Curious", 15]], "subject_to_observer": [["Neutral", 25], ["Unaware", 20]]},
        "target_state": {"observer": {"Appreciative": 25, "Hesitant": 20}, "subject": {"Neutral": 30, "Unresponsive": 20}},
        "actions": {
            "contemplate_approach": {
                "description": "Observer studies subject with mixed anticipation",
                "author_delta": {"Curious": 10, "Hesitant": 5},
                "target_delta": {"Unaware": 10, "Neutral": 5}
            }
        }
    },
    "mentorship_and_guidance": {
        "name": "Mentorship and Guidance",
        "description": "Older character teaching younger ones through experience",
        "participant_roles": ["mentor", "student"],
        "conditions": {"mentor_to_student": [["Patient", 20], ["Benevolent", 15]], "student_to_mentor": [["Eager to learn", 20], ["Respectful", 15]]},
        "target_state": {"mentor": {"Patient": 30, "Benevolent": 25}, "student": {"Eager to learn": 30, "Respectful": 25}},
        "actions": {
            "teach_lesson": {
                "description": "Mentor shares wisdom through demonstration",
                "author_delta": {"Patient": 10, "Benevolent": 5},
                "target_delta": {"Eager to learn": 10, "Respectful": 5}
            }
        }
    },
    "community_cooperation": {
        "name": "Community Cooperation",
        "description": "Friends working together to solve problems",
        "participant_roles": ["friend_a", "friend_b"],
        "conditions": {"friend_a_to_friend_b": [["Cooperative", 20], ["Supportive", 15]], "friend_b_to_friend_a": [["Trusting", 20], ["Grateful", 15]]},
        "target_state": {"friend_a": {"Cooperative": 30, "Supportive": 25}, "friend_b": {"Trusting": 30, "Grateful": 25}},
        "actions": {
            "consult_friend": {
                "description": "Seeking advice and help from trusted companion",
                "author_delta": {"Vulnerable": 10, "Trusting": 5},
                "target_delta": {"Supportive": 10, "Encouraging": 5}
            }
        }
    },
    "curious_investigation": {
        "name": "Curious Investigation",
        "description": "Characters investigate a puzzling behavior through observation and discussion",
        "participant_roles": ["observer", "subject"],
        "conditions": {"observer_to_subject": [["Curious", 25], ["Suspicious", 15]], "subject_to_observer": [["Neutral", 20]]},
        "target_state": {"observer": {"Curious": 35, "Determined": 25}, "subject": {"Unaware": 30}},
        "actions": {
            "observe_and_discuss": {
                "description": "Watch and analyze unusual behavior",
                "author_delta": {"Curious": 10, "Suspicious": 5},
                "target_delta": {"Unaware": 10}
            }
        }
    },
    "mocking_doubt": {
        "name": "Mocking Doubt",
        "description": "Characters express disbelief and mock someone's claims",
        "participant_roles": ["skeptic", "claimant"],
        "conditions": {"skeptic_to_claimant": [["Mocking", 20], ["Disrespectful", 15]], "claimant_to_skeptic": [["Confident", 20]]},
        "target_state": {"skeptic": {"Mocking": 30, "Amused": 25}, "claimant": {"Confident": 30, "Driven": 20}},
        "actions": {
            "express_disbelief": {
                "description": "Laugh at and question someone's assertion",
                "author_delta": {"Mocking": 10, "Amused": 5},
                "target_delta": {"Confident": 5}
            }
        }
    },
    "courtly_succession": {
        "name": "Courtly Succession",
        "description": "Royal succession protocol during monarch's death",
        "participant_roles": ["royal_family", "courtiers"],
        "conditions": {"royal_family_to_courtiers": [["Respectful", 20], ["Serious", 15]], "courtiers_to_royal_family": [["Respectful", 25], ["Dutiful", 20]]},
        "target_state": {"royal_family": {"Respectful": 30, "Dutiful": 25}, "courtiers": {"Respectful": 35, "Obedient": 30}},
        "actions": {
            "await_succession": {
                "description": "Courtiers gather respectfully during royal transition",
                "author_delta": {"Respectful": 10, "Dutiful": 10},
                "target_delta": {"Respectful": 15, "Obedient": 10}
            }
        }
    },
    "royal_family_duty": {
        "name": "Royal Family Duty",
        "description": "Family members fulfill final duties to dying monarch",
        "participant_roles": ["immediate_family", "dying_monarch"],
        "conditions": {"immediate_family_to_dying_monarch": [["Dutiful", 25], ["Respectful", 20]], "dying_monarch_to_immediate_family": [["Benevolent", 15], ["Protective", 10]]},
        "target_state": {"immediate_family": {"Dutiful": 35, "Respectful": 30}, "dying_monarch": {"Benevolent": 25, "Protective": 20}},
        "actions": {
            "deathbed_vigil": {
                "description": "Family maintains vigil at monarch's deathbed",
                "author_delta": {"Dutiful": 15, "Respectful": 10},
                "target_delta": {"Benevolent": 10, "Protective": 10}
            }
        }
    },
    "академическое_сотрудничество": {
        "name": "Академическое сотрудничество",
        "description": "Совместная научная работа исследователей",
        "participant_roles": ["ученый_a", "ученый_b"],
        "conditions": {"ученый_a_to_ученый_b": [["Respectful", 20], ["Cooperative", 15]], "ученый_b_to_ученый_a": [["Respectful", 20], ["Cooperative", 15]]},
        "target_state": {"ученый_a": {"Respectful": 30, "Cooperative": 25}, "ученый_b": {"Respectful": 30, "Cooperative": 25}},
        "actions": {
            "совместная_публикация": {
                "description": "Издание совместного научного труда",
                "author_delta": {"Respectful": 10, "Cooperative": 10},
                "target_delta": {"Respectful": 10, "Cooperative": 10}
            }
        }
    },
    "научное_просвещение": {
        "name": "Научное просвещение",
        "description": "Передача знаний от эксперта к общественности",
        "participant_roles": ["эксперт", "читатель"],
        "conditions": {"эксперт_to_читатель": [["Knowledgeable", 20], ["Benevolent", 15]], "читатель_to_эксперт": [["Curious", 20], ["Respectful", 15]]},
        "target_state": {"эксперт": {"Knowledgeable": 30, "Benevolent": 25}, "читатель": {"Curious": 30, "Respectful": 25}},
        "actions": {
            "публикация_труда": {
                "description": "Издание научной работы для широкой аудитории",
                "author_delta": {"Benevolent": 10, "Responsible": 10},
                "target_delta": {"Grateful": 10, "Eager to learn": 10}
            }
        }
    },
    "collaborative_appreciation": {
        "name": "Collaborative Appreciation",
        "description": "Committee acknowledges contributors for their work",
        "participant_roles": ["committee", "contributors"],
        "conditions": {"committee_to_contributors": [["Grateful", 25], ["Respectful", 20]], "contributors_to_committee": [["Loyal", 20], ["Supportive", 15]]},
        "target_state": {"committee": {"Grateful": 30, "Respectful": 25}, "contributors": {"Loyal": 25, "Supportive": 20}},
        "actions": {
            "acknowledge_contributions": {
                "description": "Formally recognize and thank contributors",
                "author_delta": {"Respectful": 10},
                "target_delta": {"Grateful": 10, "Loyal": 5}
            }
        }
    },
    "pilgrims_quest": {
        "name": "Pilgrim's Quest",
        "description": "Spiritual journey driven by trust and truth",
        "participant_roles": ["pilgrim", "world"],
        "conditions": {"pilgrim_to_world": [["Trusting", 25], ["Curious", 20]], "world_to_pilgrim": [["Neutral", 15], ["Inspiring", 10]]},
        "target_state": {"pilgrim": {"Trusting": 30, "Determined": 25, "Inspired": 20}, "world": {"Admiring": 20, "Respectful": 15}},
        "actions": {
            "travel_and_learn": {
                "description": "Journey through lands seeking knowledge",
                "author_delta": {"Trusting": 10, "Inspired": 5},
                "target_delta": {"Admiring": 5, "Respectful": 5}
            }
        }
    },
    "natures_teacher": {
        "name": "Nature's Teacher",
        "description": "Learning from nature and marginalized beings",
        "participant_roles": ["seeker", "nature"],
        "conditions": {"seeker_to_nature": [["Respectful", 20], ["Eager to learn", 25]], "nature_to_seeker": [["Neutral", 10], ["Supportive", 15]]},
        "target_state": {"seeker": {"Respectful": 25, "Grateful": 20, "Humble": 15}, "nature": {"Benevolent": 20, "Protective": 15}},
        "actions": {
            "commune_with_nature": {
                "description": "Share experiences with natural world",
                "author_delta": {"Humble": 10, "Grateful": 5},
                "target_delta": {"Benevolent": 10, "Protective": 5}
            }
        }
    },
    "наставничество_и_восхищение": {
        "name": "Наставничество и восхищение",
        "description": "Отношения восхищения и передачи навыков между поколениями",
        "participant_roles": ["father", "son"],
        "conditions": {"father_to_son": [["Admiring", 20], ["Protective", 15]], "son_to_father": [["Admiring", 25], ["Respectful", 20]]},
        "target_state": {"father": {"Proud": 30, "Protective": 25}, "son": {"Eager to learn": 35, "Admiring": 30}},
        "actions": {
            "skill_transmission": {
                "description": "Передача боевых навыков и жизненной мудрости",
                "author_delta": {"Proud": 10, "Protective": 5},
                "target_delta": {"Admiring": 10, "Confident": 8}
            }
        }
    },
    "романтическое_увлечение": {
        "name": "Романтическое увлечение",
        "description": "Взаимное притяжение между солдатом и девушкой",
        "participant_roles": ["soldier", "maiden"],
        "conditions": {"soldier_to_maiden": [["Enthusiastic", 25], ["Admiring", 20]], "maiden_to_soldier": [["Trusting", 15], ["Curious", 20]]},
        "target_state": {"soldier": {"Enthusiastic": 35, "Protective": 25}, "maiden": {"Trusting": 30, "Enthusiastic": 25}},
        "actions": {
            "courtship": {
                "description": "Проявление интереса и внимания",
                "author_delta": {"Enthusiastic": 10, "Sincere": 8},
                "target_delta": {"Trusting": 10, "Enthusiastic": 8}
            }
        }
    },
    "loyalty_and_duty": {
        "name": "Loyalty and Duty",
        "description": "Relationship between ruler and servant based on loyalty and duty",
        "participant_roles": ["ruler", "servant"],
        "conditions": {"ruler_to_servant": [["Trusting", 25], ["Expectant", 20]], "servant_to_ruler": [["Loyal", 30], ["Dutiful", 25]]},
        "target_state": {"ruler": {"Confident": 30, "Secure": 25}, "servant": {"Responsible": 30, "Obedient": 25}},
        "actions": {
            "serve_faithfully": {
                "description": "Servant performs duties reliably",
                "author_delta": {"Loyal": 10, "Dutiful": 10},
                "target_delta": {"Trusting": 10, "Confident": 5}
            }
        }
    },
    "respectful_legacy": {
        "name": "Respectful Legacy",
        "description": "Deep respect and loyalty between leader and follower across time",
        "participant_roles": ["leader", "follower"],
        "conditions": {"leader_to_follower": [["Respectful", 25], ["Trusting", 20]], "follower_to_leader": [["Respectful", 30], ["Loyal", 25], ["Grateful", 20]]},
        "target_state": {"leader": {"Respectful": 35, "Benevolent": 25}, "follower": {"Loyal": 35, "Respectful": 30, "Grateful": 25}},
        "actions": {
            "give_homage": {
                "description": "Pay royal salute and honor",
                "author_delta": {"Respectful": 15, "Loyal": 10},
                "target_delta": {"Respectful": 15, "Benevolent": 10}
            }
        }
    },
    "loyalty_to_authority": {
        "name": "Loyalty to Authority",
        "description": "Subordinate expressing devotion and praise to leader",
        "participant_roles": ["subordinate", "leader"],
        "conditions": {"subordinate_to_leader": [["Respectful", 25], ["Loyal", 20], ["Grateful", 15]], "leader_to_subordinate": [["Benevolent", 20], ["Protective", 15]]},
        "target_state": {"subordinate": {"Loyal": 30, "Respectful": 25}, "leader": {"Benevolent": 25, "Protective": 20}},
        "actions": {
            "praise_leader": {
                "description": "Offer titles of honor and recognition",
                "author_delta": {"Respectful": 10, "Loyal": 5},
                "target_delta": {"Benevolent": 8, "Protective": 7}
            }
        }
    },
    "historical_preservation": {
        "name": "Historical Preservation",
        "description": "Writer preserving cultural heritage through narrative",
        "participant_roles": ["preserver", "culture"],
        "conditions": {"preserver_to_culture": [["Respectful", 20], ["Dutiful", 18], ["Inspired", 15]], "culture_to_preserver": [["Neutral", 10]]},
        "target_state": {"preserver": {"Dutiful": 25, "Respectful": 20}, "culture": {"Neutral": 10}},
        "actions": {
            "document_traditions": {
                "description": "Record historical tales and customs",
                "author_delta": {"Dutiful": 10, "Respectful": 8},
                "target_delta": {"Neutral": 5}
            }
        }
    },
    "общественное_служение": {
        "name": "Общественное служение",
        "description": "Схема безвозмездной помощи и поддержки сообщества",
        "participant_roles": ["distributor", "public"],
        "conditions": {"distributor_to_public": [["Benevolent", 25], ["Supportive", 20]], "public_to_distributor": [["Grateful", 20], "Trusting", 15]},
        "target_state": {"distributor": {"Benevolent": 35, "Supportive": 30}, "public": {"Grateful": 30, "Trusting": 25}},
        "actions": {
            "free_distribution": {
                "description": "Бесплатное распространение книги",
                "author_delta": {"Benevolent": 15, "Supportive": 10},
                "target_delta": {"Grateful": 15, "Trusting": 10}
            }
        }
    },
    "rescue_and_gratitude": {
        "name": "Rescue and Gratitude",
        "description": "Paddy rescues someone from peril, creating bond of gratitude",
        "participant_roles": ["rescuer", "rescued"],
        "conditions": {"rescuer_to_rescued": [["Kind-hearted", 20], ["Responsible", 15]], "rescued_to_rescuer": [["Vulnerable", 25], ["Grateful", 20]]},
        "target_state": {"rescuer": {"Kind-hearted": 30, "Responsible": 25}, "rescued": {"Grateful": 35, "Trusting": 25}},
        "actions": {
            "rescue_action": {
                "description": "Paddy performs rescue from mud/slough",
                "author_delta": {"Responsible": 10, "Confident": 5},
                "target_delta": {"Grateful": 15, "Trusting": 10}
            }
        }
    },
    "welcoming_hospitality": {
        "name": "Welcoming Hospitality",
        "description": "Irish welcome creates supportive community bonds",
        "participant_roles": ["host", "traveler"],
        "conditions": {"host_to_traveler": [["Kind-hearted", 25], ["Supportive", 20]], "traveler_to_host": [["Grateful", 20], ["Trusting", 15]]},
        "target_state": {"host": {"Benevolent": 30, "Supportive": 25}, "traveler": {"Grateful": 30, "Secure": 20}},
        "actions": {
            "welcome_action": {
                "description": "Irish welcome offered to wretched wanderers",
                "author_delta": {"Kind-hearted": 10, "Supportive": 10},
                "target_delta": {"Grateful": 15, "Secure": 10}
            }
        }
    },
    "mentorstudent_relationship": {
        "name": "Mentor-Student Relationship",
        "description": "Poetic lineage and artistic influence",
        "participant_roles": ["senior_poet", "junior_poet"],
        "conditions": {"senior_poet_to_junior_poet": [["Respectful", 20], ["Supportive", 15]], "junior_poet_to_senior_poet": [["Admiring", 20], ["Eager to learn", 15]]},
        "target_state": {"senior_poet": {"Benevolent": 25, "Praiseworthy": 20}, "junior_poet": {"Inspired": 25, "Grateful": 20}},
        "actions": {
            "artistic_influence": {
                "description": "Senior poet inspires and guides junior",
                "author_delta": {"Benevolent": 10},
                "target_delta": {"Inspired": 10, "Eager to learn": 5}
            }
        }
    },
    "noble_leadership": {
        "name": "Noble Leadership",
        "description": "Feudal lord's relationship with community",
        "participant_roles": ["lord", "people"],
        "conditions": {"lord_to_people": [["Benevolent", 20], ["Responsible", 15]], "people_to_lord": [["Loyal", 20], ["Respectful", 15]]},
        "target_state": {"lord": {"Trusting": 25, "Kind-hearted": 20}, "people": {"Grateful": 25, "Supportive": 20}},
        "actions": {
            "indulgent_governance": {
                "description": "Lord governs with wisdom and compassion",
                "author_delta": {"Kind-hearted": 10},
                "target_delta": {"Grateful": 10, "Loyal": 5}
            }
        }
    },
    "heroic_mentor": {
        "name": "Heroic Mentor",
        "description": "Experienced hero guiding and inspiring others",
        "participant_roles": ["hero", "protégé"],
        "conditions": {"hero_to_protégé": [["Supportive", 20], ["Encouraging", 15]], "protégé_to_hero": [["Admiring", 20], ["Eager to learn", 15]]},
        "target_state": {"hero": {"Confident": 25, "Responsible": 20}, "protégé": {"Inspired": 25, "Driven": 20}},
        "actions": {
            "mentor_guidance": {
                "description": "Hero shares wisdom and experience",
                "author_delta": {"Supportive": 10},
                "target_delta": {"Inspired": 10, "Eager to learn": 5}
            }
        }
    },
    "rivalry_conflict": {
        "name": "Rivalry Conflict",
        "description": "Intense competition between adversaries",
        "participant_roles": ["protagonist", "antagonist"],
        "conditions": {"protagonist_to_antagonist": [["Competitive", 20], ["Determined", 15]], "antagonist_to_protagonist": [["Disrespectful", 20], ["Confrontational", 15]]},
        "target_state": {"protagonist": {"Resilient": 25, "Focused": 20}, "antagonist": {"Mocking": 25, "Insecure": 20}},
        "actions": {
            "confrontation": {
                "description": "Direct challenge between rivals",
                "author_delta": {"Bold": 10, "Competitive": 5},
                "target_delta": {"Defensive": 10, "Suspicious": 5}
            }
        }
    },
    "territorial_claim": {
        "name": "Territorial Claim",
        "description": "Claiming ownership through discovery and development",
        "participant_roles": ["explorer", "competitor"],
        "conditions": {"explorer_to_competitor": [["Protective", 25], ["Suspicious", 20]], "competitor_to_explorer": [["Competitive", 25], ["Distrustful", 20]]},
        "target_state": {"explorer": {"Protective": 35, "Responsible": 30}, "competitor": {"Competitive": 35, "Driven": 30}},
        "actions": {
            "establish_ranch": {
                "description": "Building infrastructure to secure territory",
                "author_delta": {"Protective": 15, "Confident": 10},
                "target_delta": {"Competitive": 15, "Determined": 10}
            }
        }
    },
    "resource_protection": {
        "name": "Resource Protection",
        "description": "Defending valuable resources from threats",
        "participant_roles": ["defender", "threat"],
        "conditions": {"defender_to_threat": [["Cautious", 25], ["Determined", 20]], "threat_to_defender": [["Driven", 25], ["Bold", 20]]},
        "target_state": {"defender": {"Responsible": 35, "Focused": 30}, "threat": {"Bold": 35, "Competitive": 30}},
        "actions": {
            "build_defenses": {
                "description": "Creating protective measures for resources",
                "author_delta": {"Responsible": 15, "Secure": 10},
                "target_delta": {"Driven": 15, "Resilient": 10}
            }
        }
    },
    "loyal_protector": {
        "name": "Loyal Protector",
        "description": "Devoted follower protecting leader's interests",
        "participant_roles": ["follower", "leader"],
        "conditions": {"follower_to_leader": [["Loyal", 25], ["Protective", 20]], "leader_to_follower": [["Trusting", 15], ["Respectful", 10]]},
        "target_state": {"follower": {"Loyal": 30, "Protective": 25}, "leader": {"Trusting": 20, "Respectful": 15}},
        "actions": {
            "defend_leader": {
                "description": "Follower defends leader's property and reputation",
                "author_delta": {"Loyal": 10, "Protective": 10},
                "target_delta": {"Trusting": 5, "Grateful": 5}
            }
        }
    },
    "emergency_response": {
        "name": "Emergency Response",
        "description": "Leader takes command during crisis",
        "participant_roles": ["leader", "subordinate"],
        "conditions": {"leader_to_subordinate": [["Responsible", 20], ["Determined", 15]], "subordinate_to_leader": [["Obedient", 15], ["Dependent", 10]]},
        "target_state": {"leader": {"Responsible": 25, "Determined": 20, "Focused": 15}, "subordinate": {"Obedient": 20, "Dependent": 15}},
        "actions": {
            "crisis_command": {
                "description": "Leader gives urgent orders during emergency",
                "author_delta": {"Responsible": 10, "Determined": 10},
                "target_delta": {"Obedient": 10, "Driven": 5}
            }
        }
    },
    "knowledge_sharing": {
        "name": "Knowledge Sharing",
        "description": "Authors sharing expertise with learners",
        "participant_roles": ["author", "learner"],
        "conditions": {"author_to_learner": [["Benevolent", 20], ["Supportive", 15]], "learner_to_author": [["Eager to learn", 20], ["Respectful", 15]]},
        "target_state": {"author": {"Benevolent": 30, "Supportive": 25}, "learner": {"Eager to learn": 30, "Respectful": 25}},
        "actions": {
            "publish_guide": {
                "description": "Create educational material for public use",
                "author_delta": {"Benevolent": 10, "Supportive": 10},
                "target_delta": {"Eager to learn": 10, "Grateful": 10}
            }
        }
    },
    "selfimprovement": {
        "name": "Self-Improvement",
        "description": "Individual pursuing personal development",
        "participant_roles": ["self", "knowledge"],
        "conditions": {"self_to_knowledge": [["Eager to learn", 20], ["Goal-oriented", 15]], "knowledge_to_self": [["Neutral", 20]]},
        "target_state": {"self": {"Confident": 30, "Goal-oriented": 25}, "knowledge": {"Neutral": 30}},
        "actions": {
            "study_self": {
                "description": "Engage with self-instruction materials",
                "author_delta": {"Eager to learn": 10, "Goal-oriented": 10},
                "target_delta": {"Neutral": 10}
            }
        }
    },
    "моральное_наставничество": {
        "name": "Моральное наставничество",
        "description": "Развитие моральных качеств через руководство",
        "participant_roles": ["mentor", "student"],
        "conditions": {"mentor_to_student": [["Benevolent", 20], ["Patient", 15]], "student_to_mentor": [["Respectful", 20], ["Eager to learn", 15]]},
        "target_state": {"mentor": {"Benevolent": 30, "Patient": 25}, "student": {"Respectful": 30, "Eager to learn": 25}},
        "actions": {
            "moral_guidance": {
                "description": "Наставник демонстрирует моральные принципы",
                "author_delta": {"Benevolent": 10},
                "target_delta": {"Respectful": 10}
            }
        }
    },
    "интеллектуальное_сотрудничество": {
        "name": "Интеллектуальное сотрудничество",
        "description": "Совместное развитие интеллектуальных способностей",
        "participant_roles": ["teacher", "learner"],
        "conditions": {"teacher_to_learner": [["Supportive", 20], ["Encouraging", 15]], "learner_to_teacher": [["Curious", 20], ["Grateful", 15]]},
        "target_state": {"teacher": {"Supportive": 30, "Encouraging": 25}, "learner": {"Curious": 30, "Grateful": 25}},
        "actions": {
            "knowledge_sharing": {
                "description": "Учитель передает знания и навыки",
                "author_delta": {"Supportive": 10},
                "target_delta": {"Curious": 10}
            }
        }
    },
    "благодарность_за_услугу": {
        "name": "Благодарность за услугу",
        "description": "Схема взаимных обязательств за оказанную услугу",
        "participant_roles": ["benefactor", "recipient"],
        "conditions": {"benefactor_to_recipient": [["Grateful", 20], ["Indebted", 25]], "recipient_to_benefactor": [["Benevolent", 15], ["Slightly Superior", 10]]},
        "target_state": {"benefactor": {"Grateful": 30, "Respectful": 20}, "recipient": {"Benevolent": 25, "Confident": 15}},
        "actions": {
            "express_gratitude": {
                "description": "Выражение благодарности за услугу",
                "author_delta": {"Grateful": 10, "Respectful": 5},
                "target_delta": {"Benevolent": 8, "Confident": 5}
            }
        }
    },
    "романтическое_покровительство": {
        "name": "Романтическое покровительство",
        "description": "Схема защиты от романтических интересов",
        "participant_roles": ["protector", "protected"],
        "conditions": {"protector_to_protected": [["Protective", 25], ["Suspicious", 15]], "protected_to_protector": [["Respectful", 20], ["Hesitant", 10]]},
        "target_state": {"protector": {"Protective": 30, "Responsible": 20}, "protected": {"Respectful": 25, "Obedient": 15}},
        "actions": {
            "warn_against_romance": {
                "description": "Предупреждение о нежелательных романтических связях",
                "author_delta": {"Protective": 10, "Serious": 8},
                "target_delta": {"Hesitant": 8, "Respectful": 5}
            }
        }
    },
    "deceptive_assistance": {
        "name": "Deceptive Assistance",
        "description": "False help with hidden mockery",
        "participant_roles": ["deceiver", "victim"],
        "conditions": {"deceiver_to_victim": [["Mocking", 25], ["Amused", 15]], "victim_to_deceiver": [["Trusting", 20], ["Respectful", 10]]},
        "target_state": {"deceiver": {"Mocking": 35, "Amused": 25}, "victim": {"Distrustful": 30, "Indignant": 20}},
        "actions": {
            "reveal_deception": {
                "description": "Expose the false assistance",
                "author_delta": {"Mocking": 10, "Bold": 5},
                "target_delta": {"Distrustful": 15, "Indignant": 10}
            }
        }
    },
    "protective_regret": {
        "name": "Protective Regret",
        "description": "Remorse for harming innocent bystander",
        "participant_roles": ["regretful", "protected"],
        "conditions": {"regretful_to_protected": [["Respectful", 15], ["Protective", 10]], "protected_to_regretful": [["Unaware", 20], ["Neutral", 10]]},
        "target_state": {"regretful": {"Respectful": 25, "Protective": 15}, "protected": {"Secure": 20, "Respectful": 10}},
        "actions": {
            "express_regret": {
                "description": "Show remorse for collateral damage",
                "author_delta": {"Respectful": 10, "Protective": 5},
                "target_delta": {"Secure": 10, "Respectful": 5}
            }
        }
    },
    "деловой_энтузиазм": {
        "name": "Деловой энтузиазм",
        "description": "Траллибер проявляет чрезмерный энтузиазм в продаже свиней",
        "participant_roles": ["seller", "customer"],
        "conditions": {"seller_to_customer": [["Enthusiastic", 25], ["Trusting", 15]], "customer_to_seller": [["Confused", 20], ["Hesitant", 15]]},
        "target_state": {"seller": {"Enthusiastic": 35, "Confident": 25}, "customer": {"Surprised": 30, "Unaware": 20}},
        "actions": {
            "push_to_pig_stye": {
                "description": "Насильно заталкивает клиента в свинарник",
                "author_delta": {"Enthusiastic": 10, "Bold": 15},
                "target_delta": {"Surprised": 20, "Vulnerable": 15}
            }
        }
    },
    "неуважительное_обращение": {
        "name": "Неуважительное обращение",
        "description": "Траллибер обращается с Адамсом грубо и неуважительно",
        "participant_roles": ["aggressor", "victim"],
        "conditions": {"aggressor_to_victim": [["Disrespectful", 20], ["Mocking", 15]], "victim_to_aggressor": [["Vulnerable", 25], ["Resilient", 10]]},
        "target_state": {"aggressor": {"Disrespectful": 30, "Unkind": 20}, "victim": {"Vulnerable": 35, "Patient": 15}},
        "actions": {
            "force_into_mud": {
                "description": "Бросает человека в грязь",
                "author_delta": {"Unkind": 10, "Mocking": 15},
                "target_delta": {"Vulnerable": 25, "Resilient": 10}
            }
        }
    },
    "parental_responsibility": {
        "name": "Parental Responsibility",
        "description": "Parent's duty to educate themselves for child welfare",
        "participant_roles": ["parent", "child"],
        "conditions": {"parent_to_child": [["Protective", 25], ["Responsible", 20]], "child_to_parent": [["Dependent", 25], ["Trusting", 20]]},
        "target_state": {"parent": {"Responsible": 30, "Protective": 25}, "child": {"Secure": 30, "Healthy": 25}},
        "actions": {
            "educate_self": {
                "description": "Parent learns childcare knowledge",
                "author_delta": {"Confident": 10, "Responsible": 10},
                "target_delta": {"Secure": 10, "Protected": 10}
            }
        }
    },
    "ignorance_consequences": {
        "name": "Ignorance Consequences",
        "description": "Negative outcomes from lack of parental education",
        "participant_roles": ["ignorant_parent", "vulnerable_child"],
        "conditions": {"ignorant_parent_to_vulnerable_child": [["Unaware", 25], ["Insecure", 20]], "vulnerable_child_to_ignorant_parent": [["Vulnerable", 25], ["Dependent", 20]]},
        "target_state": {"ignorant_parent": {"Insecure": 30, "Distrustful": 25}, "vulnerable_child": {"Vulnerable": 30, "Insecure": 25}},
        "actions": {
            "neglect_education": {
                "description": "Parent fails to learn proper care",
                "author_delta": {"Insecure": 10, "Distrustful": 10},
                "target_delta": {"Vulnerable": 10, "Insecure": 10}
            }
        }
    },
    "expert_guidance": {
        "name": "Expert Guidance",
        "description": "Physician provides knowledge to inexperienced mothers",
        "participant_roles": ["expert", "learner"],
        "conditions": {"expert_to_learner": [["Supportive", 20], ["Responsible", 15]], "learner_to_expert": [["Trusting", 20], ["Eager to learn", 15]]},
        "target_state": {"expert": {"Supportive": 30, "Responsible": 25}, "learner": {"Trusting": 30, "Confident": 25}},
        "actions": {
            "provide_instruction": {
                "description": "Expert shares medical knowledge",
                "author_delta": {"Supportive": 10, "Responsible": 5},
                "target_delta": {"Trusting": 10, "Confident": 5}
            }
        }
    },
    "nature_vs_tradition": {
        "name": "Nature vs Tradition",
        "description": "Scientific approach challenges traditional nursing practices",
        "participant_roles": ["modern_practitioner", "traditional_nurse"],
        "conditions": {"modern_practitioner_to_traditional_nurse": [["Respectful", 15], ["Confident", 20]], "traditional_nurse_to_modern_practitioner": [["Suspicious", 15], ["Defensive", 20]]},
        "target_state": {"modern_practitioner": {"Confident": 30, "Responsible": 25}, "traditional_nurse": {"Open": 25, "Cooperative": 20}},
        "actions": {
            "correct_misconception": {
                "description": "Challenge harmful traditional practices",
                "author_delta": {"Confident": 10, "Responsible": 5},
                "target_delta": {"Open": 10, "Cooperative": 5}
            }
        }
    },
    "colonial_dependency": {
        "name": "Colonial Dependency",
        "description": "European men relying on local island resources and people for survival",
        "participant_roles": ["european_men", "island_community"],
        "conditions": {"european_men_to_island_community": [["Dependent", 25], ["Pragmatic", 20]], "island_community_to_european_men": [["Neutral", 15], ["Supportive", 10]]},
        "target_state": {"european_men": {"Dependent": 30, "Pragmatic": 25}, "island_community": {"Neutral": 20, "Supportive": 15}},
        "actions": {
            "rely_on_local_support": {
                "description": "European men accept help from island community",
                "author_delta": {"Dependent": 10, "Grateful": 5},
                "target_delta": {"Supportive": 8, "Responsible": 5}
            }
        }
    },
    "social_hierarchy": {
        "name": "Social Hierarchy",
        "description": "Former officers maintaining status while adapting to island life",
        "participant_roles": ["former_officers", "island_audience"],
        "conditions": {"former_officers_to_island_audience": [["Prideful", 20], ["Nostalgic", 15]], "island_audience_to_former_officers": [["Curious", 18], ["Amused", 12]]},
        "target_state": {"former_officers": {"Prideful": 25, "Nostalgic": 20}, "island_audience": {"Curious": 22, "Amused": 15}},
        "actions": {
            "share_memories": {
                "description": "Former officers entertain with stories of past life",
                "author_delta": {"Prideful": 8, "Nostalgic": 10},
                "target_delta": {"Curious": 8, "Amused": 7}
            }
        }
    },
    "shared_misery_bond": {
        "name": "Shared Misery Bond",
        "description": "Connection formed through common suffering and destitution",
        "participant_roles": ["destitute_man_a", "destitute_man_b", "destitute_man_c"],
        "conditions": {"destitute_man_a_to_destitute_man_b": [["Vulnerable", 25], ["Resilient", 15]], "destitute_man_b_to_destitute_man_a": [["Vulnerable", 25], ["Resilient", 15]]},
        "target_state": {"destitute_man_a": {"Supportive": 20, "Empathetic": 20}, "destitute_man_b": {"Supportive": 20, "Empathetic": 20}},
        "actions": {
            "share_suffering": {
                "description": "Acknowledge mutual hardship",
                "author_delta": {"Vulnerable": 10},
                "target_delta": {"Empathetic": 10}
            }
        }
    },
    "intellectual_refuge": {
        "name": "Intellectual Refuge",
        "description": "Using literature as escape from physical deprivation",
        "participant_roles": ["reader", "memory_figures"],
        "conditions": {"reader_to_memory_figures": [["Nostalgic", 30], ["Vulnerable", 20]], "memory_figures_to_reader": [["Neutral", 10]]},
        "target_state": {"reader": {"Resilient": 25, "Inspired": 15}, "memory_figures": {"Neutral": 10}},
        "actions": {
            "study_virgil": {
                "description": "Read classical literature for comfort",
                "author_delta": {"Resilient": 15, "Inspired": 10},
                "target_delta": {"Neutral": 5}
            }
        }
    },
    "учительученик": {
        "name": "Учитель-ученик",
        "description": "Моральная схема образовательного взаимодействия",
        "participant_roles": ["teacher", "student"],
        "conditions": {"teacher_to_student": [["Kind-hearted", 25], ["Supportive", 20]], "student_to_teacher": [["Trusting", 20], ["Eager to learn", 25]]},
        "target_state": {"teacher": {"Nurturing": 30, "Patient": 25}, "student": {"Respectful": 30, "Grateful": 25}},
        "actions": {
            "storytelling": {
                "description": "Учитель рассказывает истории для утешения и обучения",
                "author_delta": {"Kind-hearted": 10, "Supportive": 10},
                "target_delta": {"Trusting": 10, "Grateful": 10}
            }
        }
    },
    "культурный_обмен": {
        "name": "Культурный обмен",
        "description": "Взаимное обогащение через межкультурное общение",
        "participant_roles": ["native_speaker", "foreign_listener"],
        "conditions": {"native_speaker_to_foreign_listener": [["Sincere", 20], ["Open", 25]], "foreign_listener_to_native_speaker": [["Curious", 25], ["Respectful", 20]]},
        "target_state": {"native_speaker": {"Confident": 30, "Inspiring": 25}, "foreign_listener": {"Admiring": 30, "Inspired": 25}},
        "actions": {
            "cultural_sharing": {
                "description": "Передача культурных знаний и традиций",
                "author_delta": {"Open": 10, "Sincere": 10},
                "target_delta": {"Curious": 10, "Admiring": 10}
            }
        }
    },
    "cultural_bridge": {
        "name": "Cultural Bridge",
        "description": "Teacher introduces foreign traditions to Japanese child",
        "participant_roles": ["teacher", "student"],
        "conditions": {"teacher_to_student": [["Patient", 20], ["Encouraging", 15]], "student_to_teacher": [["Curious", 20], ["Eager to learn", 15]]},
        "target_state": {"teacher": {"Patient": 30, "Encouraging": 25}, "student": {"Curious": 30, "Eager to learn": 25}},
        "actions": {
            "storytelling": {
                "description": "Teacher shares Christmas story",
                "author_delta": {"Patient": 10},
                "target_delta": {"Curious": 10}
            },
            "cultural_explanation": {
                "description": "Explains foreign concepts like cradle",
                "author_delta": {"Encouraging": 10},
                "target_delta": {"Eager to learn": 10}
            }
        }
    },
    "diligent_student": {
        "name": "Diligent Student",
        "description": "Child works hard despite challenges",
        "participant_roles": ["student", "teacher"],
        "conditions": {"student_to_teacher": [["Determined", 20], ["Respectful", 15]], "teacher_to_student": [["Supportive", 20], ["Protective", 15]]},
        "target_state": {"student": {"Determined": 30, "Respectful": 25}, "teacher": {"Supportive": 30, "Protective": 25}},
        "actions": {
            "hard_work": {
                "description": "Student works faster than others",
                "author_delta": {"Determined": 10},
                "target_delta": {"Admiring": 10}
            },
            "caring_concern": {
                "description": "Teacher notices student's tiredness",
                "author_delta": {"Protective": 10},
                "target_delta": {"Grateful": 10}
            }
        }
    },
    "наследник_традиции": {
        "name": "Наследник традиции",
        "description": "Сохранение и передача культурного наследия",
        "participant_roles": ["descendant", "tradition"],
        "conditions": {"descendant_to_tradition": [["Respectful", 25], ["Loyal", 20]], "tradition_to_descendant": [["Inspiring", 20], ["Protective", 15]]},
        "target_state": {"descendant": {"Respectful": 35, "Loyal": 30}, "tradition": {"Inspiring": 30, "Protective": 25}},
        "actions": {
            "dedication_to_father": {
                "description": "Посвящение книги памяти отца",
                "author_delta": {"Loyal": 15, "Grateful": 10},
                "target_delta": {"Protective": 10, "Inspiring": 5}
            }
        }
    },
    "исторический_подход_к_изложению": {
        "name": "Исторический подход к изложению",
        "description": "Автор отстаивает хронологический метод изложения против систематического",
        "participant_roles": ["автор", "читатель"],
        "conditions": {"автор_to_читатель": [["Respectful", 20], ["Responsible", 15]], "читатель_to_автор": [["Curious", 15], ["Trusting", 10]]},
        "target_state": {"автор": {"Confident": 25, "Responsible": 20}, "читатель": {"Eager to learn": 20, "Respectful": 15}},
        "actions": {
            "хронологическое_изложение": {
                "description": "Следование историческому развитию законов",
                "author_delta": {"Confident": 10, "Responsible": 5},
                "target_delta": {"Eager to learn": 10, "Respectful": 5}
            }
        }
    },
    "защита_аутентичности": {
        "name": "Защита аутентичности",
        "description": "Автор защищает сохранение оригинальной структуры против искусственной систематизации",
        "participant_roles": ["автор", "критик"],
        "conditions": {"автор_to_критик": [["Bold", 20], ["Respectful", 15]], "критик_to_автор": [["Suspicious", 15], ["Curious", 10]]},
        "target_state": {"автор": {"Confident": 30, "Respectful": 20}, "критик": {"Admiring": 20, "Trusting": 15}},
        "actions": {
            "сохранение_оригинала": {
                "description": "Отказ от искусственной перегруппировки материала",
                "author_delta": {"Confident": 10, "Bold": 5},
                "target_delta": {"Admiring": 10, "Trusting": 5}
            }
        }
    },
    "trusting_traveler": {
        "name": "Trusting Traveler",
        "description": "Traveler places trust in unfamiliar territory",
        "participant_roles": ["traveler", "land"],
        "conditions": {"traveler_to_land": [["Trusting", 20], ["Curious", 15]], "land_to_traveler": [["Neutral", 20]]},
        "target_state": {"traveler": {"Trusting": 30, "Enthusiastic": 25}, "land": {"Neutral": 30}},
        "actions": {
            "observe_scenery": {
                "description": "Traveler observes beautiful landscape",
                "author_delta": {"Trusting": 10, "Enthusiastic": 10},
                "target_delta": {"Neutral": 10}
            }
        }
    },
    "familiarity_vs_fear": {
        "name": "Familiarity vs Fear",
        "description": "Contrast between stranger's fear and local's confidence",
        "participant_roles": ["stranger", "local"],
        "conditions": {"stranger_to_environment": [["Cautious", 25], ["Fearful", 20]], "local_to_environment": [["Confident", 30], ["Secure", 25]]},
        "target_state": {"stranger": {"Cautious": 35, "Respectful": 20}, "local": {"Confident": 40, "Secure": 30}},
        "actions": {
            "experience_transit": {
                "description": "Experience the viaduct crossing",
                "author_delta": {"Confident": 15, "Secure": 10},
                "target_delta": {"Cautious": -10, "Trusting": 15}
            }
        }
    },
    "heroic_rescue_attempt": {
        "name": "Heroic Rescue Attempt",
        "description": "Attempting to save someone in immediate danger",
        "participant_roles": ["rescuer", "victim"],
        "conditions": {"rescuer_to_victim": [["Protective", 25], ["Responsible", 20]], "victim_to_rescuer": [["Dependent", 25], ["Vulnerable", 20]]},
        "target_state": {"rescuer": {"Protective": 30, "Responsible": 25}, "victim": {"Dependent": 30, "Vulnerable": 25}},
        "actions": {
            "attempt_rescue": {
                "description": "Risking oneself to save another",
                "author_delta": {"Bold": 15, "Responsible": 10},
                "target_delta": {"Grateful": 15, "Secure": 10}
            }
        }
    },
    "collective_emergency_response": {
        "name": "Collective Emergency Response",
        "description": "Group reaction to sudden crisis",
        "participant_roles": ["witness", "community"],
        "conditions": {"witness_to_community": [["Shocked", 20], ["Cooperative", 15]], "community_to_witness": [["Supportive", 20], ["Responsible", 15]]},
        "target_state": {"witness": {"Shocked": 25, "Cooperative": 20}, "community": {"Supportive": 25, "Responsible": 20}},
        "actions": {
            "organize_help": {
                "description": "Coordinating emergency assistance",
                "author_delta": {"Responsible": 10, "Supportive": 10},
                "target_delta": {"Grateful": 10, "Secure": 10}
            }
        }
    },
    "community_protection": {
        "name": "Community Protection",
        "description": "Group solidarity against perceived external threat",
        "participant_roles": ["community_members", "potential_threat"],
        "conditions": {"community_members_to_potential_threat": [["Suspicious", 25], ["Protective", 20]], "potential_threat_to_community_members": [["Indifferent", 15]]},
        "target_state": {"community_members": {"Protective": 30, "Trusting": 25}, "potential_threat": {"Defensive": 20}},
        "actions": {
            "mutual_reassurance": {
                "description": "Members look at each other to confirm innocence",
                "author_delta": {"Trusting": 10},
                "target_delta": {"Secure": 10}
            }
        }
    },
    "compassionate_authority": {
        "name": "Compassionate Authority",
        "description": "Respected figure provides calm leadership in crisis",
        "participant_roles": ["authority_figure", "community"],
        "conditions": {"authority_figure_to_community": [["Compassionate", 25], ["Confident", 20]], "community_to_authority_figure": [["Respectful", 20], ["Dependent", 15]]},
        "target_state": {"authority_figure": {"Responsible": 30, "Calm": 25}, "community": {"Secure": 25, "Trusting": 20}},
        "actions": {
            "calm_assessment": {
                "description": "Authority figure provides factual analysis of situation",
                "author_delta": {"Confident": 10},
                "target_delta": {"Secure": 10}
            }
        }
    },
    "family_guardianship": {
        "name": "Family Guardianship",
        "description": "Elder caring for orphaned grandchildren",
        "participant_roles": ["grandfather", "grandson"],
        "conditions": {"grandfather_to_grandson": [["Protective", 25], ["Nurturing", 20], ["Responsible", 20]], "grandson_to_grandfather": [["Dependent", 20], ["Respectful", 15], ["Grateful", 15]]},
        "target_state": {"grandfather": {"Protective": 30, "Responsible": 25}, "grandson": {"Dependent": 25, "Respectful": 20}},
        "actions": {
            "care_for": {
                "description": "Providing parental care to orphans",
                "author_delta": {"Nurturing": 10, "Responsible": 10},
                "target_delta": {"Dependent": 10, "Grateful": 10}
            }
        }
    },
    "coming_of_age_transition": {
        "name": "Coming of Age Transition",
        "description": "Children maturing into young adults",
        "participant_roles": ["guardian", "youth"],
        "conditions": {"guardian_to_youth": [["Supportive", 20], ["Trusting", 15], ["Proud", 15]], "youth_to_guardian": [["Confident", 15], ["Independent", 15], ["Respectful", 15]]},
        "target_state": {"guardian": {"Supportive": 25, "Trusting": 20}, "youth": {"Confident": 20, "Independent": 20}},
        "actions": {
            "acknowledge_growth": {
                "description": "Recognizing maturity and capability",
                "author_delta": {"Proud": 10, "Trusting": 10},
                "target_delta": {"Confident": 10, "Independent": 10}
            }
        }
    },
    "collaborative_preparation": {
        "name": "Collaborative Preparation",
        "description": "Group working together to gather necessary resources",
        "participant_roles": ["organizer", "contributor"],
        "conditions": {"organizer_to_contributor": [["Responsible", 15], ["Supportive", 10]], "contributor_to_organizer": [["Cooperative", 15], ["Trusting", 10]]},
        "target_state": {"organizer": {"Goal-oriented": 20, "Confident": 15}, "contributor": {"Loyal": 20, "Dutiful": 15}},
        "actions": {
            "resource_sharing": {
                "description": "Sharing equipment and supplies for common goal",
                "author_delta": {"Benevolent": 8, "Supportive": 7},
                "target_delta": {"Grateful": 8, "Cooperative": 7}
            }
        }
    },
    "democratic_leadership": {
        "name": "Democratic Leadership",
        "description": "Structured authority with democratic decision-making",
        "participant_roles": ["leader", "crew"],
        "conditions": {"leader_to_crew": [["Responsible", 20], ["Respectful", 15]], "crew_to_leader": [["Trusting", 20], ["Obedient", 15]]},
        "target_state": {"leader": {"Confident": 30, "Responsible": 25}, "crew": {"Cooperative": 30, "Loyal": 25}},
        "actions": {
            "establish_rules": {
                "description": "Leader sets clear governance structure",
                "author_delta": {"Responsible": 10},
                "target_delta": {"Trusting": 10}
            },
            "accept_authority": {
                "description": "Crew agrees to follow leadership in specific domains",
                "author_delta": {"Cooperative": 10},
                "target_delta": {"Confident": 10}
            }
        }
    },
    "моральный_договор": {
        "name": "Моральный договор",
        "description": "Соглашение о соблюдении этических норм и уважении чужой собственности",
        "participant_roles": ["mentor", "students"],
        "conditions": {"mentor_to_students": [["Trusting", 25], ["Respectful", 20]], "students_to_mentor": [["Respectful", 25], ["Responsible", 20]]},
        "target_state": {"mentor": {"Trusting": 30, "Supportive": 25}, "students": {"Responsible": 30, "Loyal": 25}},
        "actions": {
            "sign_agreement": {
                "description": "Подписание моральных обязательств",
                "author_delta": {"Trusting": 10},
                "target_delta": {"Responsible": 10}
            }
        }
    },
    "наставничество_и_доверие": {
        "name": "Наставничество и доверие",
        "description": "Взрослый доверяет молодым самостоятельность при минимальном контроле",
        "participant_roles": ["uncle", "boys"],
        "conditions": {"uncle_to_boys": [["Trusting", 30], ["Supportive", 25]], "boys_to_uncle": [["Respectful", 25], ["Grateful", 20]]},
        "target_state": {"uncle": {"Confident": 30, "Benevolent": 25}, "boys": {"Responsible": 30, "Dutiful": 25}},
        "actions": {
            "farewell_encouragement": {
                "description": "Прощальное напутствие и передача ответственности",
                "author_delta": {"Supportive": 10},
                "target_delta": {"Confident": 10}
            }
        }
    },
    "authorreader_knowledge_transfer": {
        "name": "Author-Reader Knowledge Transfer",
        "description": "Author shares historical research with readers",
        "participant_roles": ["author", "reader"],
        "conditions": {"author_to_reader": [["Trusting", 20], ["Respectful", 15]], "reader_to_author": [["Eager to learn", 20], ["Curious", 15]]},
        "target_state": {"author": {"Confident": 25, "Responsible": 20}, "reader": {"Inspired": 25, "Knowledgeable": 20}},
        "actions": {
            "publish_research": {
                "description": "Author publishes historical review",
                "author_delta": {"Confident": 10, "Responsible": 10},
                "target_delta": {"Inspired": 10, "Eager to learn": 10}
            }
        }
    },
    "volunteer_collaboration": {
        "name": "Volunteer Collaboration",
        "description": "Volunteers work together to preserve knowledge",
        "participant_roles": ["volunteer", "public"],
        "conditions": {"volunteer_to_public": [["Benevolent", 20], ["Supportive", 15]], "public_to_volunteer": [["Grateful", 20], ["Respectful", 15]]},
        "target_state": {"volunteer": {"Dutiful": 25, "Cooperative": 20}, "public": {"Trusting": 25, "Grateful": 20}},
        "actions": {
            "distribute_ebook": {
                "description": "Volunteers make knowledge freely available",
                "author_delta": {"Benevolent": 10, "Cooperative": 10},
                "target_delta": {"Grateful": 10, "Trusting": 10}
            }
        }
    },
    "spiritual_disappointment": {
        "name": "Spiritual Disappointment",
        "description": "Initial religious enthusiasm fading into disappointment and uncertainty",
        "participant_roles": ["seeker", "faith"],
        "conditions": {"seeker_to_faith": [["Trusting", 15], ["Enthusiastic", 15], ["Disappointed", 20]], "faith_to_seeker": [["Neutral", 20]]},
        "target_state": {"seeker": {"Disappointed": 25, "Insecure": 20, "Curious": 15}, "faith": {"Neutral": 25}},
        "actions": {
            "seek_understanding": {
                "description": "Search for deeper spiritual meaning",
                "author_delta": {"Curious": 10, "Determined": 5},
                "target_delta": {"Neutral": -5}
            }
        }
    },
    "guided_spiritual_growth": {
        "name": "Guided Spiritual Growth",
        "description": "Mentor guiding seekers toward solid spiritual foundation",
        "participant_roles": ["mentor", "seeker"],
        "conditions": {"mentor_to_seeker": [["Supportive", 20], ["Encouraging", 15], ["Benevolent", 15]], "seeker_to_mentor": [["Trusting", 15], ["Eager to learn", 20], ["Respectful", 15]]},
        "target_state": {"mentor": {"Supportive": 25, "Patient": 20, "Inspiring": 15}, "seeker": {"Trusting": 20, "Eager to learn": 25, "Hopeful": 15}},
        "actions": {
            "offer_guidance": {
                "description": "Provide spiritual direction and principles",
                "author_delta": {"Supportive": 10, "Confident": 5},
                "target_delta": {"Trusting": 10, "Hopeful": 10}
            }
        }
    },
    "опытный_наставник_и_ученики": {
        "name": "Опытный наставник и ученики",
        "description": "Старший опытный человек дает совет и поддержку младшим",
        "participant_roles": ["mentor", "students"],
        "conditions": {"mentor_to_students": [["Trusting", 20], ["Supportive", 20]], "students_to_mentor": [["Respectful", 20], ["Eager to learn", 20]]},
        "target_state": {"mentor": {"Supportive": 30, "Responsible": 25}, "students": {"Confident": 30, "Grateful": 25}},
        "actions": {
            "give_advice": {
                "description": "Дать практические инструкции",
                "author_delta": {"Supportive": 10},
                "target_delta": {"Confident": 10, "Trusting": 5}
            }
        }
    },
    "старший_брат_и_младший_брат_в_опасности": {
        "name": "Старший брат и младший брат в опасности",
        "description": "Старший брат защищает и успокаивает младшего в кризисной ситуации",
        "participant_roles": ["older_brother", "younger_brother"],
        "conditions": {"older_brother_to_younger_brother": [["Protective", 25], ["Responsible", 20]], "younger_brother_to_older_brother": [["Dependent", 25], ["Vulnerable", 20]]},
        "target_state": {"older_brother": {"Protective": 35, "Confident": 20}, "younger_brother": {"Secure": 25, "Trusting": 20}},
        "actions": {
            "reassure": {
                "description": "Успокоить и ободрить в опасности",
                "author_delta": {"Protective": 10, "Responsible": 5},
                "target_delta": {"Secure": 10, "Trusting": 5}
            }
        }
    },
    "community_preservation": {
        "name": "Community Preservation",
        "description": "Community values historical preservation and collective safety",
        "participant_roles": ["community", "architect"],
        "conditions": {"community_to_architect": [["Trusting", 25], ["Respectful", 20]], "architect_to_community": [["Responsible", 25], ["Dutiful", 20]]},
        "target_state": {"community": {"Secure": 30, "Grateful": 25}, "architect": {"Confident": 30, "Praiseworthy": 25}},
        "actions": {
            "rebuild_church": {
                "description": "Community commissions new church after old one collapses",
                "author_delta": {"Trusting": 10, "Expectant": 10},
                "target_delta": {"Responsible": 10, "Driven": 10}
            }
        }
    },
    "historical_reverence": {
        "name": "Historical Reverence",
        "description": "Respect for historical legacy and cultural continuity",
        "participant_roles": ["present_generation", "past_generations"],
        "conditions": {"present_generation_to_past_generations": [["Respectful", 30], ["Grateful", 25]], "past_generations_to_present_generation": [["Inspiring", 25]]},
        "target_state": {"present_generation": {"Respectful": 35, "Dutiful": 30}, "past_generations": {"Admiring": 30}},
        "actions": {
            "preserve_traditions": {
                "description": "Maintain historical sites and cultural memories",
                "author_delta": {"Respectful": 15, "Loyal": 10},
                "target_delta": {"Inspiring": 15}
            }
        }
    },
    "superstitious_avoidance": {
        "name": "Superstitious Avoidance",
        "description": "Boatmen refuse to transport passengers due to supernatural beliefs",
        "participant_roles": ["boatmen", "spectral_figure"],
        "conditions": {"boatmen_to_spectral_figure": [["Distrustful", 25], ["Cautious", 20]], "spectral_figure_to_boatmen": [["Indifferent", 25]]},
        "target_state": {"boatmen": {"Distrustful": 30, "Cautious": 25}, "spectral_figure": {"Indifferent": 30}},
        "actions": {
            "refuse_passage": {
                "description": "Boatmen decline transportation after dark",
                "author_delta": {"Cautious": 10},
                "target_delta": {"Indifferent": 5}
            }
        }
    },
    "supernatural_awe": {
        "name": "Supernatural Awe",
        "description": "Villagers fear and respect the spectral maiden",
        "participant_roles": ["villagers", "spectral_maiden"],
        "conditions": {"villagers_to_spectral_maiden": [["Respectful", 20], ["Cautious", 15]], "spectral_maiden_to_villagers": [["Indifferent", 25]]},
        "target_state": {"villagers": {"Respectful": 25, "Cautious": 20}, "spectral_maiden": {"Indifferent": 30}},
        "actions": {
            "observe_specter": {
                "description": "Villagers watch the ghostly voyage with fear",
                "author_delta": {"Cautious": 8},
                "target_delta": {"Indifferent": 5}
            }
        }
    },
    "loyalty_beyond_death": {
        "name": "Loyalty Beyond Death",
        "description": "Ghostly devotion to lost love",
        "participant_roles": ["isabel", "lord_hugh"],
        "conditions": {"isabel_to_lord_hugh": [["Loyal", 25], ["Loving", 25]], "lord_hugh_to_isabel": [["Loyal", 25], ["Grateful", 20]]},
        "target_state": {"isabel": {"Loyal": 30, "Determined": 25}, "lord_hugh": {"Grateful": 30, "Loyal": 25}},
        "actions": {
            "nightly_visitation": {
                "description": "Ghost searches for beloved",
                "author_delta": {"Determined": 10, "Loyal": 10},
                "target_delta": {"Grateful": 10, "Loving": 5}
            }
        }
    },
    "fear_of_the_supernatural": {
        "name": "Fear of the Supernatural",
        "description": "Terror towards ghostly presence",
        "participant_roles": ["witnesses", "isabel"],
        "conditions": {"witnesses_to_isabel": [["Fearful", 30], ["Cautious", 25]], "isabel_to_witnesses": [["Indifferent", 20], ["Focused", 20]]},
        "target_state": {"witnesses": {"Fearful": 35, "Cautious": 30}, "isabel": {"Focused": 25, "Driven": 20}},
        "actions": {
            "ghostly_appearance": {
                "description": "Spectral ship causes terror",
                "author_delta": {"Focused": 10, "Determined": 5},
                "target_delta": {"Fearful": 15, "Cautious": 10}
            }
        }
    },
    "coastal_navigation_partnership": {
        "name": "Coastal Navigation Partnership",
        "description": "Collaborative journey through coastal landmarks",
        "participant_roles": ["navigator", "observer"],
        "conditions": {"navigator_to_observer": [["Trusting", 20], ["Responsible", 15]], "observer_to_navigator": [["Respectful", 20], ["Grateful", 15]]},
        "target_state": {"navigator": {"Confident": 25, "Responsible": 20}, "observer": {"Trusting": 25, "Admiring": 20}},
        "actions": {
            "point_out_landmark": {
                "description": "Identify coastal features",
                "author_delta": {"Confident": 10},
                "target_delta": {"Trusting": 10}
            }
        }
    },
    "weather_resilience_bond": {
        "name": "Weather Resilience Bond",
        "description": "Shared endurance through changing conditions",
        "participant_roles": ["experienced", "learner"],
        "conditions": {"experienced_to_learner": [["Supportive", 20], ["Patient", 15]], "learner_to_experienced": [["Eager to learn", 20], ["Respectful", 15]]},
        "target_state": {"experienced": {"Responsible": 25, "Protective": 20}, "learner": {"Resilient": 25, "Grateful": 20}},
        "actions": {
            "describe_weather_changes": {
                "description": "Explain coastal weather patterns",
                "author_delta": {"Supportive": 10},
                "target_delta": {"Eager to learn": 10}
            }
        }
    }
}
