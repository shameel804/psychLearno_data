

const Map<String, List<Map<String, dynamic>>> allCourses = {
  // ---------------------------------------------------------------------------
  // 1. FOUNDATIONS
  // ---------------------------------------------------------------------------
  'Psychology Foundations': [
    {
      'id': 'intro_psychology',
      'name': 'Introduction to Psychology',
      'icon': 'assets/images/courses/intro_psychology.webp',
      'color': 0xFF7C4DFF,
      'description':
          'Explore the science of mind and behavior — perception, cognition, emotion, motivation, personality, and the major schools of psychological thought.',
      'isPremium': false,
      'estimatedHours': 20,
      'category': 'Psychology Foundations',
    },
    {
      'id': 'history_of_psychology',
      'name': 'History of Psychology',
      'icon': 'assets/images/courses/history_psychology.webp',
      'color': 0xFF8D6E63,
      'description':
          'Trace psychology from ancient philosophy through structuralism, behaviorism, psychoanalysis, humanism, and modern cognitive neuroscience.',
      'isPremium': false,
      'estimatedHours': 15,
      'category': 'Psychology Foundations',
    },
    {
      'id': 'research_methods_psychology',
      'name': 'Research Methods in Psychology',
      'icon': 'assets/images/courses/research_methods.webp',
      'color': 0xFF5C6BC0,
      'description':
          'Learn experimental design, surveys, case studies, correlational methods, ethics in research, statistical analysis, and evidence-based reasoning.',
      'isPremium': false,
      'estimatedHours': 25,
      'category': 'Psychology Foundations',
    },
    {
      'id': 'biopsychology',
      'name': 'Biopsychology & Neuroscience',
      'icon': 'assets/images/courses/biopsychology.webp',
      'color': 0xFFE53935,
      'description':
          'Understand the biological basis of behavior — neurons, neurotransmitters, brain structures, the nervous system, hormones, and brain imaging.',
      'isPremium': true,
      'estimatedHours': 30,
      'category': 'Psychology Foundations',
    },
    {
      'id': 'neuropsychology',
      'name': 'Neuropsychology',
      'icon': 'assets/images/courses/neuropsychology.webp',
      'color': 0xFFD50000,
      'description':
          'Study brain injuries, cognitive rehabilitation, neurological conditions, neuropsychological assessment, brain plasticity, and brain-behavior relationships.',
      'isPremium': true,
      'estimatedHours': 30,
      'category': 'Psychology Foundations',
    },
  ],

  // ---------------------------------------------------------------------------
  // 2. COGNITIVE PSYCHOLOGY
  // ---------------------------------------------------------------------------
  'Cognitive Psychology': [
    {
      'id': 'cognitive_psychology',
      'name': 'Cognitive Psychology',
      'icon': 'assets/images/courses/cognitive_psychology.webp',
      'color': 0xFF1E88E5,
      'description':
          'Study how we perceive, attend, remember, think, solve problems, make decisions, and use language — the core processes of the mind.',
      'isPremium': false,
      'estimatedHours': 25,
      'category': 'Cognitive Psychology',
    },
    {
      'id': 'memory_and_learning',
      'name': 'Memory & Learning',
      'icon': 'assets/images/courses/memory_learning.webp',
      'color': 0xFF039BE5,
      'description':
          'Explore encoding, storage, retrieval, forgetting, classical & operant conditioning, observational learning, and memory improvement techniques.',
      'isPremium': false,
      'estimatedHours': 20,
      'category': 'Cognitive Psychology',
    },
    {
      'id': 'thinking_and_decision_making',
      'name': 'Thinking & Decision Making',
      'icon': 'assets/images/courses/thinking_decisions.webp',
      'color': 0xFF00ACC1,
      'description':
          'Learn heuristics, cognitive biases, problem solving strategies, creativity, reasoning fallacies, and how we make choices under uncertainty.',
      'isPremium': true,
      'estimatedHours': 25,
      'category': 'Cognitive Psychology',
    },
    {
      'id': 'language_and_thought',
      'name': 'Language & Thought',
      'icon': 'assets/images/courses/language_thought.webp',
      'color': 0xFF26A69A,
      'description':
          'Understand language acquisition, linguistic relativity, bilingualism, semantics, pragmatics, and the relationship between language and cognition.',
      'isPremium': true,
      'estimatedHours': 20,
      'category': 'Cognitive Psychology',
    },
  ],

  // ---------------------------------------------------------------------------
  // 3. DEVELOPMENTAL PSYCHOLOGY
  // ---------------------------------------------------------------------------
  'Developmental Psychology': [
    {
      'id': 'developmental_psychology',
      'name': 'Developmental Psychology',
      'icon': 'assets/images/courses/developmental_psychology.webp',
      'color': 0xFFFF7043,
      'description':
          'Study human development across the lifespan — prenatal, infancy, childhood, adolescence, adulthood, and aging.',
      'isPremium': false,
      'estimatedHours': 30,
      'category': 'Developmental Psychology',
    },
    {
      'id': 'child_psychology',
      'name': 'Child Psychology',
      'icon': 'assets/images/courses/child_psychology.webp',
      'color': 0xFFFF8A65,
      'description':
          'Explore Piaget\'s stages, attachment theory, language development, moral reasoning, play, socialization, and cognitive milestones in children.',
      'isPremium': false,
      'estimatedHours': 25,
      'category': 'Developmental Psychology',
    },
    {
      'id': 'adolescent_psychology',
      'name': 'Adolescent Psychology',
      'icon': 'assets/images/courses/adolescent_psychology.webp',
      'color': 0xFFF4511E,
      'description':
          'Understand identity formation, puberty, peer influence, risk-taking, brain development, and emotional regulation during adolescence.',
      'isPremium': true,
      'estimatedHours': 20,
      'category': 'Developmental Psychology',
    },
    {
      'id': 'aging_psychology',
      'name': 'Psychology of Aging',
      'icon': 'assets/images/courses/aging_psychology.webp',
      'color': 0xFFBF360C,
      'description':
          'Learn about cognitive changes, wisdom, retirement, grief, dementia, resilience, and psychological well-being in later life.',
      'isPremium': true,
      'estimatedHours': 20,
      'category': 'Developmental Psychology',
    },
  ],

  // ---------------------------------------------------------------------------
  // 4. SOCIAL PSYCHOLOGY
  // ---------------------------------------------------------------------------
  'Social Psychology': [
    {
      'id': 'social_psychology',
      'name': 'Social Psychology',
      'icon': 'assets/images/courses/social_psychology.webp',
      'color': 0xFFAB47BC,
      'description':
          'Learn how people influence and are influenced by others — attitudes, conformity, obedience, group dynamics, persuasion, and social cognition.',
      'isPremium': false,
      'estimatedHours': 25,
      'category': 'Social Psychology',
    },
    {
      'id': 'prejudice_and_discrimination',
      'name': 'Prejudice & Discrimination',
      'icon': 'assets/images/courses/prejudice.webp',
      'color': 0xFF9C27B0,
      'description':
          'Explore stereotypes, implicit bias, in-group/out-group dynamics, systemic discrimination, and strategies for reducing prejudice.',
      'isPremium': true,
      'estimatedHours': 20,
      'category': 'Social Psychology',
    },
    {
      'id': 'group_behavior',
      'name': 'Group Behavior & Influence',
      'icon': 'assets/images/courses/group_behavior.webp',
      'color': 0xFF7B1FA2,
      'description':
          'Study groupthink, social loafing, deindividuation, leadership, mob psychology, bystander effect, and collective decision making.',
      'isPremium': true,
      'estimatedHours': 20,
      'category': 'Social Psychology',
    },
    {
      'id': 'attraction_relationships',
      'name': 'Attraction & Relationships',
      'icon': 'assets/images/courses/attraction_relationships.webp',
      'color': 0xFFE91E63,
      'description':
          'Understand the psychology of attraction, love, attachment styles, relationship maintenance, conflict, jealousy, and relationship dissolution.',
      'isPremium': true,
      'estimatedHours': 20,
      'category': 'Social Psychology',
    },
    {
      'id': 'psychology_of_loneliness',
      'name': 'Psychology of Loneliness',
      'icon': 'assets/images/courses/loneliness.webp',
      'color': 0xFF4A148C,
      'description':
          'Understand the epidemic of loneliness — social isolation, its health effects, digital-age disconnection, belonging, and strategies for meaningful connection.',
      'isPremium': true,
      'estimatedHours': 15,
      'category': 'Social Psychology',
    },
  ],

  // ---------------------------------------------------------------------------
  // 5. PERSONALITY PSYCHOLOGY
  // ---------------------------------------------------------------------------
  'Personality Psychology': [
    {
      'id': 'personality_psychology',
      'name': 'Personality Psychology',
      'icon': 'assets/images/courses/personality_psychology.webp',
      'color': 0xFF5E35B1,
      'description':
          'Explore major personality theories — trait models, Big Five, psychodynamic approaches, humanistic theory, and personality assessment.',
      'isPremium': false,
      'estimatedHours': 25,
      'category': 'Personality Psychology',
    },
    {
      'id': 'psychodynamic_theories',
      'name': 'Psychodynamic Theories',
      'icon': 'assets/images/courses/psychodynamic.webp',
      'color': 0xFF4527A0,
      'description':
          'Study Freud, Jung, Adler, and modern psychodynamic perspectives — the unconscious, defense mechanisms, archetypes, and psychosexual development.',
      'isPremium': true,
      'estimatedHours': 25,
      'category': 'Personality Psychology',
    },
    {
      'id': 'self_and_identity',
      'name': 'Self & Identity',
      'icon': 'assets/images/courses/self_identity.webp',
      'color': 0xFF6A1B9A,
      'description':
          'Understand self-concept, self-esteem, self-efficacy, identity development, narrative identity, and how culture shapes the self.',
      'isPremium': true,
      'estimatedHours': 20,
      'category': 'Personality Psychology',
    },
  ],

  // ---------------------------------------------------------------------------
  // 6. CLINICAL & ABNORMAL PSYCHOLOGY
  // ---------------------------------------------------------------------------
  'Clinical & Abnormal Psychology': [
    {
      'id': 'abnormal_psychology',
      'name': 'Abnormal Psychology',
      'icon': 'assets/images/courses/abnormal_psychology.webp',
      'color': 0xFFD32F2F,
      'description':
          'Understand psychological disorders — anxiety, depression, schizophrenia, bipolar disorder, OCD, PTSD, personality disorders, and the DSM framework.',
      'isPremium': false,
      'estimatedHours': 30,
      'category': 'Clinical & Abnormal Psychology',
    },
    {
      'id': 'anxiety_and_mood_disorders',
      'name': 'Anxiety & Mood Disorders',
      'icon': 'assets/images/courses/anxiety_mood.webp',
      'color': 0xFFC62828,
      'description':
          'Deep dive into generalized anxiety, panic disorder, phobias, social anxiety, major depression, bipolar disorder, and their treatments.',
      'isPremium': true,
      'estimatedHours': 25,
      'category': 'Clinical & Abnormal Psychology',
    },
    {
      'id': 'psychotherapy',
      'name': 'Psychotherapy & Treatment',
      'icon': 'assets/images/courses/psychotherapy.webp',
      'color': 0xFFEF5350,
      'description':
          'Learn about CBT, psychoanalysis, humanistic therapy, DBT, EMDR, group therapy, pharmacotherapy, and evidence-based treatment approaches.',
      'isPremium': true,
      'estimatedHours': 30,
      'category': 'Clinical & Abnormal Psychology',
    },
    {
      'id': 'trauma_psychology',
      'name': 'Trauma & PTSD',
      'icon': 'assets/images/courses/trauma_psychology.webp',
      'color': 0xFFB71C1C,
      'description':
          'Understand psychological trauma, PTSD, complex trauma, dissociation, trauma-informed care, resilience, and post-traumatic growth.',
      'isPremium': true,
      'estimatedHours': 25,
      'category': 'Clinical & Abnormal Psychology',
    },
    {
      'id': 'eating_disorders',
      'name': 'Eating Disorders & Body Image',
      'icon': 'assets/images/courses/eating_disorders.webp',
      'color': 0xFFE65100,
      'description':
          'Explore anorexia, bulimia, binge eating, body dysmorphic disorder, societal beauty standards, media influence, and evidence-based treatment approaches.',
      'isPremium': true,
      'estimatedHours': 25,
      'category': 'Clinical & Abnormal Psychology',
    },
  ],

  // ---------------------------------------------------------------------------
  // 7. HEALTH & POSITIVE PSYCHOLOGY
  // ---------------------------------------------------------------------------
  'Health & Positive Psychology': [
    {
      'id': 'health_psychology',
      'name': 'Health Psychology',
      'icon': 'assets/images/courses/health_psychology.webp',
      'color': 0xFF43A047,
      'description':
          'Explore the psychological factors in health, illness, stress, coping, pain management, health behaviors, and the mind-body connection.',
      'isPremium': false,
      'estimatedHours': 25,
      'category': 'Health & Positive Psychology',
    },
    {
      'id': 'positive_psychology',
      'name': 'Positive Psychology',
      'icon': 'assets/images/courses/positive_psychology.webp',
      'color': 0xFF66BB6A,
      'description':
          'Learn the science of happiness, well-being, flow, gratitude, strengths, meaning, optimism, and flourishing from Martin Seligman and beyond.',
      'isPremium': false,
      'estimatedHours': 20,
      'category': 'Health & Positive Psychology',
    },
    {
      'id': 'stress_and_coping',
      'name': 'Stress & Coping',
      'icon': 'assets/images/courses/stress_coping.webp',
      'color': 0xFF2E7D32,
      'description':
          'Understand the stress response, burnout, emotional regulation, coping strategies, mindfulness, relaxation, and building psychological resilience.',
      'isPremium': true,
      'estimatedHours': 20,
      'category': 'Health & Positive Psychology',
    },
    {
      'id': 'psychology_of_motivation',
      'name': 'Psychology of Motivation',
      'icon': 'assets/images/courses/motivation.webp',
      'color': 0xFF1B5E20,
      'description':
          'Study intrinsic vs extrinsic motivation, Maslow\'s hierarchy, self-determination theory, goal-setting, habits, and procrastination.',
      'isPremium': true,
      'estimatedHours': 20,
      'category': 'Health & Positive Psychology',
    },
  ],

  // ---------------------------------------------------------------------------
  // 8. EMOTIONS & EMOTIONAL INTELLIGENCE
  // ---------------------------------------------------------------------------
  'Emotions & Emotional Intelligence': [
    {
      'id': 'psychology_of_emotions',
      'name': 'Psychology of Emotions',
      'icon': 'assets/images/courses/emotions.webp',
      'color': 0xFFFFB300,
      'description':
          'Explore theories of emotion, basic vs complex emotions, emotional expression, emotional contagion, and the neuroscience of feelings.',
      'isPremium': false,
      'estimatedHours': 20,
      'category': 'Emotions & Emotional Intelligence',
    },
    {
      'id': 'emotional_intelligence',
      'name': 'Emotional Intelligence',
      'icon': 'assets/images/courses/emotional_intelligence.webp',
      'color': 0xFFFFA000,
      'description':
          'Develop self-awareness, self-regulation, empathy, social skills, and emotional management based on Goleman\'s EQ framework.',
      'isPremium': false,
      'estimatedHours': 20,
      'category': 'Emotions & Emotional Intelligence',
    },
    {
      'id': 'anger_management',
      'name': 'Anger Management',
      'icon': 'assets/images/courses/anger_management.webp',
      'color': 0xFFFF8F00,
      'description':
          'Understand anger triggers, physiological responses, cognitive restructuring, assertive expression, de-escalation, and anger resolution techniques.',
      'isPremium': true,
      'estimatedHours': 15,
      'category': 'Emotions & Emotional Intelligence',
    },
  ],

  // ---------------------------------------------------------------------------
  // 9. BEHAVIORAL PSYCHOLOGY
  // ---------------------------------------------------------------------------
  'Behavioral Psychology': [
    {
      'id': 'behavioral_psychology',
      'name': 'Behavioral Psychology',
      'icon': 'assets/images/courses/behavioral_psychology.webp',
      'color': 0xFF00897B,
      'description':
          'Study classical conditioning, operant conditioning, reinforcement schedules, behavior modification, and the foundations of behaviorism.',
      'isPremium': false,
      'estimatedHours': 25,
      'category': 'Behavioral Psychology',
    },
    {
      'id': 'habits_and_behavior_change',
      'name': 'Habits & Behavior Change',
      'icon': 'assets/images/courses/habits.webp',
      'color': 0xFF00796B,
      'description':
          'Learn the habit loop, nudge theory, behavior design, the stages of change model, self-control, willpower, and building lasting habits.',
      'isPremium': true,
      'estimatedHours': 20,
      'category': 'Behavioral Psychology',
    },
    {
      'id': 'addiction_psychology',
      'name': 'Psychology of Addiction',
      'icon': 'assets/images/courses/addiction.webp',
      'color': 0xFF004D40,
      'description':
          'Understand substance and behavioral addictions, reward pathways, tolerance, withdrawal, relapse prevention, and recovery psychology.',
      'isPremium': true,
      'estimatedHours': 25,
      'category': 'Behavioral Psychology',
    },
  ],

  // ---------------------------------------------------------------------------
  // 10. INDUSTRIAL-ORGANIZATIONAL PSYCHOLOGY
  // ---------------------------------------------------------------------------
  'Industrial-Organizational Psychology': [
    {
      'id': 'io_psychology',
      'name': 'I/O Psychology',
      'icon': 'assets/images/courses/io_psychology.webp',
      'color': 0xFF546E7A,
      'description':
          'Apply psychology to the workplace — employee selection, performance management, job satisfaction, leadership, team dynamics, and organizational culture.',
      'isPremium': false,
      'estimatedHours': 25,
      'category': 'Industrial-Organizational Psychology',
    },
    {
      'id': 'leadership_psychology',
      'name': 'Psychology of Leadership',
      'icon': 'assets/images/courses/leadership.webp',
      'color': 0xFF37474F,
      'description':
          'Study leadership theories, transformational leadership, emotional intelligence in leaders, power dynamics, and effective management.',
      'isPremium': true,
      'estimatedHours': 20,
      'category': 'Industrial-Organizational Psychology',
    },
    {
      'id': 'workplace_wellbeing',
      'name': 'Workplace Well-being',
      'icon': 'assets/images/courses/workplace_wellbeing.webp',
      'color': 0xFF455A64,
      'description':
          'Learn about burnout, work-life balance, psychological safety, workplace stress, employee engagement, and organizational mental health.',
      'isPremium': true,
      'estimatedHours': 20,
      'category': 'Industrial-Organizational Psychology',
    },
  ],

  // ---------------------------------------------------------------------------
  // 11. FORENSIC & CRIMINAL PSYCHOLOGY
  // ---------------------------------------------------------------------------
  'Forensic & Criminal Psychology': [
    {
      'id': 'forensic_psychology',
      'name': 'Forensic Psychology',
      'icon': 'assets/images/courses/forensic_psychology.webp',
      'color': 0xFF424242,
      'description':
          'Explore criminal profiling, eyewitness testimony, jury psychology, competency evaluations, risk assessment, and psychology in the legal system.',
      'isPremium': false,
      'estimatedHours': 25,
      'category': 'Forensic & Criminal Psychology',
    },
    {
      'id': 'criminal_psychology',
      'name': 'Criminal Psychology',
      'icon': 'assets/images/courses/criminal_psychology.webp',
      'color': 0xFF212121,
      'description':
          'Study criminal behavior, psychopathy, sociopathy, serial offending, crime causation theories, rehabilitation, and recidivism.',
      'isPremium': true,
      'estimatedHours': 25,
      'category': 'Forensic & Criminal Psychology',
    },
  ],

  // ---------------------------------------------------------------------------
  // 12. EDUCATIONAL PSYCHOLOGY
  // ---------------------------------------------------------------------------
  'Educational Psychology': [
    {
      'id': 'educational_psychology',
      'name': 'Educational Psychology',
      'icon': 'assets/images/courses/educational_psychology.webp',
      'color': 0xFF0277BD,
      'description':
          'Learn how people learn — learning styles, instructional design, classroom management, student motivation, assessment, and learning disabilities.',
      'isPremium': false,
      'estimatedHours': 25,
      'category': 'Educational Psychology',
    },
    {
      'id': 'psychology_of_learning',
      'name': 'Psychology of Learning',
      'icon': 'assets/images/courses/learning_psychology.webp',
      'color': 0xFF01579B,
      'description':
          'Explore constructivism, Vygotsky\'s ZPD, scaffolding, metacognition, spaced repetition, active recall, and effective study techniques.',
      'isPremium': true,
      'estimatedHours': 20,
      'category': 'Educational Psychology',
    },
  ],

  // ---------------------------------------------------------------------------
  // 13. CONSUMER & MEDIA PSYCHOLOGY
  // ---------------------------------------------------------------------------
  'Consumer & Media Psychology': [
    {
      'id': 'consumer_psychology',
      'name': 'Consumer Psychology',
      'icon': 'assets/images/courses/consumer_psychology.webp',
      'color': 0xFFFF6F00,
      'description':
          'Understand buying behavior, decision heuristics, brand perception, advertising influence, pricing psychology, and neuromarketing.',
      'isPremium': false,
      'estimatedHours': 20,
      'category': 'Consumer & Media Psychology',
    },
    {
      'id': 'psychology_of_social_media',
      'name': 'Psychology of Social Media',
      'icon': 'assets/images/courses/social_media_psychology.webp',
      'color': 0xFFE65100,
      'description':
          'Explore dopamine loops, fear of missing out, online identity, cyberbullying, screen addiction, echo chambers, and digital well-being.',
      'isPremium': true,
      'estimatedHours': 20,
      'category': 'Consumer & Media Psychology',
    },
    {
      'id': 'persuasion_psychology',
      'name': 'Psychology of Persuasion',
      'icon': 'assets/images/courses/persuasion.webp',
      'color': 0xFFBF360C,
      'description':
          'Learn Cialdini\'s principles, cognitive dissonance, framing effects, propaganda, manipulation tactics, and ethical persuasion.',
      'isPremium': true,
      'estimatedHours': 20,
      'category': 'Consumer & Media Psychology',
    },
    {
      'id': 'psychology_of_color',
      'name': 'Psychology of Color',
      'icon': 'assets/images/courses/color_psychology.webp',
      'color': 0xFFFF4081,
      'description':
          'Understand how colors influence mood, behavior, buying decisions, branding, cultural meanings, and emotional associations in everyday life.',
      'isPremium': true,
      'estimatedHours': 15,
      'category': 'Consumer & Media Psychology',
    },
  ],

  // ---------------------------------------------------------------------------
  // 14. CROSS-CULTURAL & EVOLUTIONARY PSYCHOLOGY
  // ---------------------------------------------------------------------------
  'Cross-Cultural & Evolutionary Psychology': [
    {
      'id': 'cross_cultural_psychology',
      'name': 'Cross-Cultural Psychology',
      'icon': 'assets/images/courses/cross_cultural.webp',
      'color': 0xFF6D4C41,
      'description':
          'Study how culture shapes behavior, cognition, emotion, self-concept, values, mental health, and social norms across societies.',
      'isPremium': true,
      'estimatedHours': 20,
      'category': 'Cross-Cultural & Evolutionary Psychology',
    },
    {
      'id': 'evolutionary_psychology',
      'name': 'Evolutionary Psychology',
      'icon': 'assets/images/courses/evolutionary_psychology.webp',
      'color': 0xFF4E342E,
      'description':
          'Explore natural selection, mate selection, survival instincts, parental investment, altruism, aggression, and evolved psychological mechanisms.',
      'isPremium': true,
      'estimatedHours': 25,
      'category': 'Cross-Cultural & Evolutionary Psychology',
    },
  ],

  // ---------------------------------------------------------------------------
  // 15. SPORTS & PERFORMANCE PSYCHOLOGY
  // ---------------------------------------------------------------------------
  'Sports & Performance Psychology': [
    {
      'id': 'sports_psychology',
      'name': 'Sports Psychology',
      'icon': 'assets/images/courses/sports_psychology.webp',
      'color': 0xFF1565C0,
      'description':
          'Learn mental toughness, visualization, goal setting, anxiety management, team cohesion, peak performance, and the psychology behind athletic excellence.',
      'isPremium': true,
      'estimatedHours': 20,
      'category': 'Sports & Performance Psychology',
    },
    {
      'id': 'performance_psychology',
      'name': 'Performance Psychology',
      'icon': 'assets/images/courses/performance_psychology.webp',
      'color': 0xFF0D47A1,
      'description':
          'Apply psychological principles to perform under pressure — flow states, focus, confidence building, choking under pressure, and deliberate practice.',
      'isPremium': true,
      'estimatedHours': 20,
      'category': 'Sports & Performance Psychology',
    },
  ],

  // ---------------------------------------------------------------------------
  // 16. PSYCHOLOGY OF SLEEP & CONSCIOUSNESS
  // ---------------------------------------------------------------------------
  'Sleep & Consciousness': [
    {
      'id': 'psychology_of_sleep',
      'name': 'Psychology of Sleep',
      'icon': 'assets/images/courses/sleep_psychology.webp',
      'color': 0xFF283593,
      'description':
          'Understand sleep stages, circadian rhythms, dreams, sleep disorders, sleep hygiene, and the impact of sleep on cognition and mental health.',
      'isPremium': true,
      'estimatedHours': 15,
      'category': 'Sleep & Consciousness',
    },
    {
      'id': 'consciousness_psychology',
      'name': 'Psychology of Consciousness',
      'icon': 'assets/images/courses/consciousness.webp',
      'color': 0xFF1A237E,
      'description':
          'Explore altered states, meditation, hypnosis, psychedelic research, daydreaming, the hard problem of consciousness, and mindfulness.',
      'isPremium': true,
      'estimatedHours': 20,
      'category': 'Sleep & Consciousness',
    },
    {
      'id': 'psychology_of_dreams',
      'name': 'Psychology of Dreams',
      'icon': 'assets/images/courses/dreams.webp',
      'color': 0xFF311B92,
      'description':
          'Explore dream theories, lucid dreaming, Freudian dream analysis, Jungian archetypes in dreams, nightmares, and the neuroscience of dreaming.',
      'isPremium': true,
      'estimatedHours': 15,
      'category': 'Sleep & Consciousness',
    },
  ],

  // ---------------------------------------------------------------------------
  // 17. SEXUALITY & GENDER PSYCHOLOGY
  // ---------------------------------------------------------------------------
  'Sexuality & Gender Psychology': [
    {
      'id': 'psychology_of_gender',
      'name': 'Psychology of Gender',
      'icon': 'assets/images/courses/gender_psychology.webp',
      'color': 0xFFAD1457,
      'description':
          'Study gender identity, gender roles, socialization, masculinity/femininity, gender differences in cognition & behavior, and intersectionality.',
      'isPremium': true,
      'estimatedHours': 20,
      'category': 'Sexuality & Gender Psychology',
    },
    {
      'id': 'psychology_of_sexuality',
      'name': 'Psychology of Human Sexuality',
      'icon': 'assets/images/courses/sexuality_psychology.webp',
      'color': 0xFF880E4F,
      'description':
          'Explore sexual development, orientation, desire, intimacy, sexual health, relationship dynamics, consent, and sexual psychology research.',
      'isPremium': true,
      'estimatedHours': 20,
      'category': 'Sexuality & Gender Psychology',
    },
  ],

  // ---------------------------------------------------------------------------
  // 18. PARENTING & FAMILY PSYCHOLOGY
  // ---------------------------------------------------------------------------
  'Parenting & Family Psychology': [
    {
      'id': 'parenting_psychology',
      'name': 'Parenting Psychology',
      'icon': 'assets/images/courses/parenting.webp',
      'color': 0xFFFF6D00,
      'description':
          'Explore authoritative, permissive, authoritarian, and uninvolved parenting styles, their effects on child development, discipline strategies, and attachment.',
      'isPremium': false,
      'estimatedHours': 20,
      'category': 'Parenting & Family Psychology',
    },
    {
      'id': 'family_systems',
      'name': 'Family Systems & Therapy',
      'icon': 'assets/images/courses/family_systems.webp',
      'color': 0xFFE64A19,
      'description':
          'Understand family dynamics, roles, boundaries, enmeshment, codependency, family therapy approaches, and systemic perspectives on behavior.',
      'isPremium': true,
      'estimatedHours': 25,
      'category': 'Parenting & Family Psychology',
    },
    {
      'id': 'couples_therapy',
      'name': 'Couples Therapy & Counseling',
      'icon': 'assets/images/courses/couples_therapy.webp',
      'color': 0xFFD84315,
      'description':
          'Learn Gottman\'s research, emotionally focused therapy, communication repair, trust rebuilding, affair recovery, and evidence-based couples interventions.',
      'isPremium': true,
      'estimatedHours': 25,
      'category': 'Parenting & Family Psychology',
    },
  ],

  // ---------------------------------------------------------------------------
  // 19. GRIEF, DEATH & EXISTENTIAL PSYCHOLOGY
  // ---------------------------------------------------------------------------
  'Grief, Death & Existential Psychology': [
    {
      'id': 'grief_and_loss',
      'name': 'Psychology of Grief & Loss',
      'icon': 'assets/images/courses/grief_loss.webp',
      'color': 0xFF4E342E,
      'description':
          'Understand the grief process, K\u00FCbler-Ross stages, complicated grief, disenfranchised grief, mourning rituals, and pathways to healing.',
      'isPremium': false,
      'estimatedHours': 20,
      'category': 'Grief, Death & Existential Psychology',
    },
    {
      'id': 'death_and_dying',
      'name': 'Death, Dying & Thanatology',
      'icon': 'assets/images/courses/death_dying.webp',
      'color': 0xFF3E2723,
      'description':
          'Explore death anxiety, end-of-life psychology, palliative care, near-death experiences, cultural attitudes toward death, and existential confrontation.',
      'isPremium': true,
      'estimatedHours': 20,
      'category': 'Grief, Death & Existential Psychology',
    },
    {
      'id': 'existential_psychology',
      'name': 'Existential Psychology',
      'icon': 'assets/images/courses/existential.webp',
      'color': 0xFF5D4037,
      'description':
          'Study meaning, freedom, isolation, and mortality through the lens of Frankl, Yalom, May, and existential-humanistic therapy.',
      'isPremium': true,
      'estimatedHours': 20,
      'category': 'Grief, Death & Existential Psychology',
    },
  ],

  // ---------------------------------------------------------------------------
  // 20. MINDFULNESS & MEDITATION
  // ---------------------------------------------------------------------------
  'Mindfulness & Meditation': [
    {
      'id': 'mindfulness_psychology',
      'name': 'Psychology of Mindfulness',
      'icon': 'assets/images/courses/mindfulness.webp',
      'color': 0xFF00BCD4,
      'description':
          'Explore mindfulness-based stress reduction (MBSR), mindfulness-based cognitive therapy (MBCT), present-moment awareness, and clinical applications.',
      'isPremium': false,
      'estimatedHours': 20,
      'category': 'Mindfulness & Meditation',
    },
    {
      'id': 'meditation_psychology',
      'name': 'Psychology of Meditation',
      'icon': 'assets/images/courses/meditation.webp',
      'color': 0xFF0097A7,
      'description':
          'Study the neuroscience of meditation, types of meditation practices, brain changes, attention training, compassion meditation, and scientific evidence.',
      'isPremium': true,
      'estimatedHours': 20,
      'category': 'Mindfulness & Meditation',
    },
  ],

  // ---------------------------------------------------------------------------
  // 21. DARK PSYCHOLOGY
  // ---------------------------------------------------------------------------
  'Dark Psychology': [
    {
      'id': 'dark_psychology',
      'name': 'Dark Psychology',
      'icon': 'assets/images/courses/dark_psychology.webp',
      'color': 0xFF212121,
      'description':
          'Explore the Dark Triad — narcissism, Machiavellianism, psychopathy — and how dark personality traits manifest in relationships, leadership, and society.',
      'isPremium': false,
      'estimatedHours': 20,
      'category': 'Dark Psychology',
    },
    {
      'id': 'psychological_manipulation',
      'name': 'Psychological Manipulation',
      'icon': 'assets/images/courses/manipulation.webp',
      'color': 0xFF424242,
      'description':
          'Recognize gaslighting, love bombing, coercive control, emotional blackmail, guilt-tripping, and learn defense strategies against manipulation.',
      'isPremium': true,
      'estimatedHours': 20,
      'category': 'Dark Psychology',
    },
  ],

  // ---------------------------------------------------------------------------
  // 22. FINANCIAL PSYCHOLOGY
  // ---------------------------------------------------------------------------
  'Financial Psychology': [
    {
      'id': 'psychology_of_money',
      'name': 'Psychology of Money',
      'icon': 'assets/images/courses/money_psychology.webp',
      'color': 0xFF388E3C,
      'description':
          'Understand financial decision-making, loss aversion, sunk cost fallacy, behavioral economics, spending habits, and your emotional relationship with money.',
      'isPremium': false,
      'estimatedHours': 20,
      'category': 'Financial Psychology',
    },
    {
      'id': 'wealth_scarcity_mindset',
      'name': 'Wealth & Scarcity Mindset',
      'icon': 'assets/images/courses/scarcity_mindset.webp',
      'color': 0xFF2E7D32,
      'description':
          'Explore abundance vs scarcity thinking, poverty psychology, financial anxiety, wealth guilt, money scripts, and building a healthy money mindset.',
      'isPremium': true,
      'estimatedHours': 15,
      'category': 'Financial Psychology',
    },
  ],

  // ---------------------------------------------------------------------------
  // 23. POLITICAL PSYCHOLOGY
  // ---------------------------------------------------------------------------
  'Political Psychology': [
    {
      'id': 'political_psychology',
      'name': 'Political Psychology',
      'icon': 'assets/images/courses/political_psychology.webp',
      'color': 0xFF1565C0,
      'description':
          'Study political behavior, voting psychology, ideology formation, political polarization, propaganda, tribalism, and the psychology behind political beliefs.',
      'isPremium': true,
      'estimatedHours': 25,
      'category': 'Political Psychology',
    },
    {
      'id': 'radicalization_psychology',
      'name': 'Radicalization & Extremism',
      'icon': 'assets/images/courses/radicalization.webp',
      'color': 0xFF0D47A1,
      'description':
          'Understand the pathways to radicalization, cult psychology, deradicalization, online extremism, groupthink in political movements, and counter-narratives.',
      'isPremium': true,
      'estimatedHours': 20,
      'category': 'Political Psychology',
    },
  ],

  // ---------------------------------------------------------------------------
  // 24. BODY LANGUAGE & NONVERBAL COMMUNICATION
  // ---------------------------------------------------------------------------
  'Body Language & Nonverbal Communication': [
    {
      'id': 'body_language',
      'name': 'Body Language',
      'icon': 'assets/images/courses/body_language.webp',
      'color': 0xFF795548,
      'description':
          'Decode posture, gestures, facial expressions, eye contact, proxemics, haptics, and the hidden messages your body sends in every interaction.',
      'isPremium': false,
      'estimatedHours': 15,
      'category': 'Body Language & Nonverbal Communication',
    },
    {
      'id': 'microexpressions',
      'name': 'Microexpressions & Deception Detection',
      'icon': 'assets/images/courses/microexpressions.webp',
      'color': 0xFF5D4037,
      'description':
          'Learn Paul Ekman\'s microexpression research, facial action coding, spotting deception cues, truth vs lie indicators, and emotional leakage.',
      'isPremium': true,
      'estimatedHours': 15,
      'category': 'Body Language & Nonverbal Communication',
    },
  ],

  // ---------------------------------------------------------------------------
  // 25. CYBER & DIGITAL PSYCHOLOGY
  // ---------------------------------------------------------------------------
  'Cyber & Digital Psychology': [
    {
      'id': 'cyber_psychology',
      'name': 'Cyber Psychology',
      'icon': 'assets/images/courses/cyber_psychology.webp',
      'color': 0xFF00838F,
      'description':
          'Study online behavior, digital identity, online disinhibition, internet trolling, virtual communities, AI relationships, and the psychology of the digital self.',
      'isPremium': false,
      'estimatedHours': 20,
      'category': 'Cyber & Digital Psychology',
    },
    {
      'id': 'gaming_psychology',
      'name': 'Gaming Psychology',
      'icon': 'assets/images/courses/gaming_psychology.webp',
      'color': 0xFF006064,
      'description':
          'Explore gaming motivation, flow in games, gaming addiction, gamification, esports psychology, violent games debate, and therapeutic uses of gaming.',
      'isPremium': true,
      'estimatedHours': 20,
      'category': 'Cyber & Digital Psychology',
    },
  ],

  // ---------------------------------------------------------------------------
  // 26. PSYCHOLOGY OF CREATIVITY
  // ---------------------------------------------------------------------------
  'Psychology of Creativity': [
    {
      'id': 'creativity_psychology',
      'name': 'Psychology of Creativity',
      'icon': 'assets/images/courses/creativity.webp',
      'color': 0xFFFF6F00,
      'description':
          'Explore divergent thinking, the creative process, creative blocks, brainstorming science, imagination, innovation psychology, and nurturing creativity.',
      'isPremium': false,
      'estimatedHours': 20,
      'category': 'Psychology of Creativity',
    },
    {
      'id': 'imagination_innovation',
      'name': 'Imagination & Innovation',
      'icon': 'assets/images/courses/imagination.webp',
      'color': 0xFFE65100,
      'description':
          'Study mental imagery, daydreaming as creative fuel, design thinking, innovation mindset, creative problem-solving, and the link between madness and genius.',
      'isPremium': true,
      'estimatedHours': 15,
      'category': 'Psychology of Creativity',
    },
  ],

  // ---------------------------------------------------------------------------
  // 27. PSYCHOLOGY OF MUSIC
  // ---------------------------------------------------------------------------
  'Psychology of Music': [
    {
      'id': 'music_psychology',
      'name': 'Psychology of Music',
      'icon': 'assets/images/courses/music_psychology.webp',
      'color': 0xFF6A1B9A,
      'description':
          'Understand how music affects mood, memory, cognition, emotions, physical performance, and explore the neuroscience behind musical experiences.',
      'isPremium': true,
      'estimatedHours': 15,
      'category': 'Psychology of Music',
    },
    {
      'id': 'music_therapy',
      'name': 'Music Therapy',
      'icon': 'assets/images/courses/music_therapy.webp',
      'color': 0xFF4A148C,
      'description':
          'Explore evidence-based music therapy for anxiety, depression, dementia, autism, pain management, and its use in clinical and educational settings.',
      'isPremium': true,
      'estimatedHours': 15,
      'category': 'Psychology of Music',
    },
  ],

  // ---------------------------------------------------------------------------
  // 28. ENVIRONMENTAL PSYCHOLOGY
  // ---------------------------------------------------------------------------
  'Environmental Psychology': [
    {
      'id': 'environmental_psychology',
      'name': 'Environmental Psychology',
      'icon': 'assets/images/courses/environmental_psychology.webp',
      'color': 0xFF558B2F,
      'description':
          'Study how physical environments affect behavior, mood, and cognition — urban vs rural, architecture, crowding, noise, and space design.',
      'isPremium': true,
      'estimatedHours': 20,
      'category': 'Environmental Psychology',
    },
    {
      'id': 'climate_nature_psychology',
      'name': 'Climate Anxiety & Nature Therapy',
      'icon': 'assets/images/courses/nature_therapy.webp',
      'color': 0xFF33691E,
      'description':
          'Explore eco-anxiety, climate grief, nature deficit disorder, ecotherapy, forest bathing, biophilia, and the healing power of the natural world.',
      'isPremium': true,
      'estimatedHours': 15,
      'category': 'Environmental Psychology',
    },
  ],

  // ---------------------------------------------------------------------------
  // 29. COMMUNICATION & TALKING TO PEOPLE
  //     Dedicated course category on how to communicate effectively
  //     with different types of people in your life.
  // ---------------------------------------------------------------------------
  'Talking to People': [
    {
      'id': 'communication_fundamentals',
      'name': 'Communication Psychology',
      'icon': 'assets/images/courses/communication_psychology.webp',
      'color': 0xFF00BFA5,
      'description':
          'Master the psychology of effective communication — active listening, nonverbal cues, assertiveness, empathy, rapport building, and conversation dynamics.',
      'isPremium': false,
      'estimatedHours': 20,
      'category': 'Talking to People',
    },
    {
      'id': 'talking_with_partner',
      'name': 'How to Talk with Your Partner',
      'icon': 'assets/images/courses/talk_partner.webp',
      'color': 0xFFE91E63,
      'description':
          'Navigate romantic communication — expressing needs, handling conflict, love languages, emotional validation, difficult conversations, and deepening intimacy.',
      'isPremium': false,
      'estimatedHours': 15,
      'category': 'Talking to People',
    },
    {
      'id': 'talking_with_friends',
      'name': 'How to Talk with Friends',
      'icon': 'assets/images/courses/talk_friends.webp',
      'color': 0xFF29B6F6,
      'description':
          'Strengthen friendships through better communication — setting boundaries, being vulnerable, resolving misunderstandings, and maintaining long-term bonds.',
      'isPremium': false,
      'estimatedHours': 12,
      'category': 'Talking to People',
    },
    {
      'id': 'talking_with_parents',
      'name': 'How to Talk with Parents',
      'icon': 'assets/images/courses/talk_parents.webp',
      'color': 0xFFFF8A65,
      'description':
          'Bridge generational gaps — managing expectations, expressing independence, handling criticism, having hard conversations, and building mutual respect.',
      'isPremium': false,
      'estimatedHours': 12,
      'category': 'Talking to People',
    },
    {
      'id': 'talking_with_children',
      'name': 'How to Talk with Children',
      'icon': 'assets/images/courses/talk_children.webp',
      'color': 0xFFFFD54F,
      'description':
          'Communicate effectively with kids — age-appropriate language, positive reinforcement, active listening, emotional coaching, and building trust.',
      'isPremium': true,
      'estimatedHours': 15,
      'category': 'Talking to People',
    },
    {
      'id': 'talking_with_colleagues',
      'name': 'How to Talk with Colleagues',
      'icon': 'assets/images/courses/talk_colleagues.webp',
      'color': 0xFF78909C,
      'description':
          'Master workplace communication — giving feedback, navigating office politics, handling disagreements, email etiquette, and professional assertiveness.',
      'isPremium': true,
      'estimatedHours': 15,
      'category': 'Talking to People',
    },
    {
      'id': 'talking_with_boss',
      'name': 'How to Talk with Your Boss',
      'icon': 'assets/images/courses/talk_boss.webp',
      'color': 0xFF455A64,
      'description':
          'Navigate power dynamics — asking for raises, managing up, delivering bad news, negotiating, accepting feedback, and building credibility.',
      'isPremium': true,
      'estimatedHours': 12,
      'category': 'Talking to People',
    },
    {
      'id': 'talking_with_strangers',
      'name': 'How to Talk with Strangers',
      'icon': 'assets/images/courses/talk_strangers.webp',
      'color': 0xFF7E57C2,
      'description':
          'Overcome social anxiety, start conversations, make small talk, read social cues, leave lasting impressions, and build new connections confidently.',
      'isPremium': false,
      'estimatedHours': 12,
      'category': 'Talking to People',
    },
    {
      'id': 'talking_with_difficult_people',
      'name': 'How to Talk with Difficult People',
      'icon': 'assets/images/courses/talk_difficult.webp',
      'color': 0xFFE53935,
      'description':
          'Handle toxic, aggressive, passive-aggressive, narcissistic, and manipulative individuals — de-escalation, boundary setting, and emotional protection.',
      'isPremium': true,
      'estimatedHours': 15,
      'category': 'Talking to People',
    },
    {
      'id': 'talking_with_elderly',
      'name': 'How to Talk with Elderly People',
      'icon': 'assets/images/courses/talk_elderly.webp',
      'color': 0xFF8D6E63,
      'description':
          'Communicate with patience and respect — addressing loneliness, cognitive changes, hearing difficulties, end-of-life topics, and preserving dignity.',
      'isPremium': true,
      'estimatedHours': 10,
      'category': 'Talking to People',
    },
    {
      'id': 'talking_in_conflict',
      'name': 'How to Talk During Conflicts',
      'icon': 'assets/images/courses/talk_conflict.webp',
      'color': 0xFFFF6F00,
      'description':
          'Master conflict resolution — non-violent communication, I-statements, de-escalation techniques, finding common ground, and productive disagreement.',
      'isPremium': true,
      'estimatedHours': 15,
      'category': 'Talking to People',
    },
    {
      'id': 'talking_in_grief',
      'name': 'How to Talk to Someone in Grief',
      'icon': 'assets/images/courses/talk_grief.webp',
      'color': 0xFF5D4037,
      'description':
          'Support people through loss — what to say and what not to say, active presence, validating emotions, and providing long-term emotional support.',
      'isPremium': true,
      'estimatedHours': 10,
      'category': 'Talking to People',
    },
    {
      'id': 'talking_with_mentally_ill',
      'name': 'How to Talk to Someone Struggling Mentally',
      'icon': 'assets/images/courses/talk_mental_health.webp',
      'color': 0xFF1976D2,
      'description':
          'Communicate with compassion about mental health — recognizing warning signs, reducing stigma, crisis conversations, and guiding people toward help.',
      'isPremium': true,
      'estimatedHours': 12,
      'category': 'Talking to People',
    },
    {
      'id': 'public_speaking_psychology',
      'name': 'Public Speaking & Presentation',
      'icon': 'assets/images/courses/public_speaking.webp',
      'color': 0xFF6A1B9A,
      'description':
          'Conquer stage fright, structure compelling talks, read your audience, use storytelling, project confidence, and master persuasive public speaking.',
      'isPremium': true,
      'estimatedHours': 15,
      'category': 'Talking to People',
    },
    {
      'id': 'talking_with_therapist',
      'name': 'How to Talk with Your Therapist',
      'icon': 'assets/images/courses/talk_therapist.webp',
      'color': 0xFF00838F,
      'description':
          'Maximize therapy sessions — opening up, setting goals, giving feedback to your therapist, discussing difficult topics, and getting the most from treatment.',
      'isPremium': true,
      'estimatedHours': 10,
      'category': 'Talking to People',
    },
    {
      'id': 'talking_with_teenagers',
      'name': 'How to Talk with Teenagers',
      'icon': 'assets/images/courses/talk_teenagers.webp',
      'color': 0xFFAB47BC,
      'description':
          'Bridge the teen communication gap — respecting autonomy, handling rebellion, discussing sensitive topics, social media conversations, and staying connected.',
      'isPremium': true,
      'estimatedHours': 12,
      'category': 'Talking to People',
    },
    {
      'id': 'talking_on_a_date',
      'name': 'How to Talk on a Date',
      'icon': 'assets/images/courses/talk_date.webp',
      'color': 0xFFF06292,
      'description':
          'Master first-date conversation — breaking the ice, reading attraction signals, asking engaging questions, avoiding awkwardness, and building romantic chemistry.',
      'isPremium': false,
      'estimatedHours': 10,
      'category': 'Talking to People',
    },
    {
      'id': 'talking_across_cultures',
      'name': 'How to Talk Across Cultures',
      'icon': 'assets/images/courses/talk_cultures.webp',
      'color': 0xFF26A69A,
      'description':
          'Navigate cross-cultural communication — avoiding cultural faux pas, understanding high/low context cultures, respectful dialogue, and global social etiquette.',
      'isPremium': true,
      'estimatedHours': 12,
      'category': 'Talking to People',
    },
  ],
};
