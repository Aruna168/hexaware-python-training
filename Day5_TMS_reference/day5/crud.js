{
const d = db.getSiblingDB('TMS_DB');
d.learner_feedback.insertOne({learner_id:104,name:'Meera',rating:3,feedback:'Good'});
printjson(d.course_content.find().toArray()); printjson(d.activity_log.find().toArray()); printjson(d.learner_feedback.find().toArray());
printjson(d.learner_feedback.findOne({learner_id:101}));
printjson(d.learner_feedback.find({rating:{$gt:3}}).toArray());
printjson(d.learner_feedback.find({rating:{$lt:3}}).toArray());
printjson(d.learner_feedback.find({rating:{$eq:4}}).toArray());
printjson(d.learner_feedback.updateOne({learner_id:102},{$set:{rating:5}}));
printjson(d.learner_feedback.updateMany({rating:{$gt:3}},{$set:{reviewed:true}}));
printjson(d.learner_feedback.deleteOne({learner_id:104}));
printjson(d.learner_feedback.deleteMany({rating:{$lt:3}}));
printjson(d.validated_feedback.insertOne({learner_id:NumberInt(101),rating:NumberInt(5),feedback:'Excellent'}));
// Deliberate validation failure.
d.validated_feedback.insertOne({learner_id:NumberInt(102),rating:NumberInt(8),feedback:'Invalid rating'});
}
