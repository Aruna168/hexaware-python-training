{
const d=db.getSiblingDB('TMS_Practical');
d.createCollection('learner_feedback'); d.createCollection('activity_log');
printjson(d.learner_feedback.insertOne({learner_id:101,name:'Kavya',feedback:'Useful',rating:5}));
printjson(d.learner_feedback.insertMany([{learner_id:102,name:'Arjun',feedback:'Clear',rating:4},{learner_id:103,name:'Meera',feedback:'More examples',rating:3}]));
printjson(d.activity_log.insertMany([{user_id:101,action:'login',activity_date:new Date(),details:'Portal'},{user_id:102,action:'enroll',activity_date:new Date(),details:'Python'},{user_id:103,action:'view',activity_date:new Date(),details:'Analytics'}]));
printjson(d.learner_feedback.find().toArray()); printjson(d.activity_log.find().toArray());
printjson(d.learner_feedback.find({rating:{$gt:3}}).toArray());
printjson(d.learner_feedback.updateOne({learner_id:102},{$set:{rating:5}}));
printjson(d.learner_feedback.deleteOne({learner_id:103}));
d.createCollection('validated_feedback',{validator:{$jsonSchema:{bsonType:'object',required:['learner_id','name','feedback','rating'],properties:{learner_id:{bsonType:'int',minimum:1},name:{bsonType:'string'},feedback:{bsonType:'string'},rating:{bsonType:'int',minimum:1,maximum:5}}}}});
printjson(d.validated_feedback.insertOne({learner_id:NumberInt(101),name:'Kavya',feedback:'Excellent',rating:NumberInt(5)}));
// Expected validation error.
d.validated_feedback.insertOne({learner_id:NumberInt(102),name:'Arjun',feedback:'Invalid',rating:NumberInt(8)});
}
