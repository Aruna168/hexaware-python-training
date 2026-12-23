{
const d = db.getSiblingDB('TMS_DB');
d.course_content.insertMany([{course_id:1,title:'Python loops',topics:['for','while']},{course_id:2,title:'Java classes',topics:['objects']},{course_id:3,title:'Analytics',topics:['statistics']}]);
d.learner_feedback.insertMany([{learner_id:101,name:'Amit',rating:5,feedback:'Useful'},{learner_id:102,name:'Nisha',rating:4,feedback:'Clear'},{learner_id:103,name:'Ravi',rating:2,feedback:'More practice'}]);
d.activity_log.insertMany([{user_id:101,action:'login',activity_date:new Date(),details:'Portal'},{user_id:102,action:'enroll',activity_date:new Date(),details:'Python'},{user_id:103,action:'view',activity_date:new Date(),details:'Java'}]);
}
