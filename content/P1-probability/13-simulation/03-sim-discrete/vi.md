---
title: Một lần gieo cho năm chốn
form: 2
quote: "Tôi từng bị đem khuấy sơn, bị ngồi lên, bị quẳng vào xó. Nay họ còn cưa tôi ra cho đủ hai màu."
by: "Một cây gậy chống trong giá để ô"
---

Con cọp giấy được cắt từ giấy gói hàng, nên một mặt có vằn, còn mặt kia có dòng chữ *hàng dễ vỡ*. Con cọp đứng trên một cái khay. Ông Bodmur đã vẽ lên khay năm chốn của thị trấn: khu vườn ở giữa, chung quanh là quán trà, gác diều, vườn quả và bến phà.

![Hình 1. Cái khay. Từ khu vườn, con cọp ở lại với xác suất 1/2, và đến mỗi chốn trong bốn chốn kia với xác suất 1/8.](figs/01-vi.svg)

Cọp đi thế nào thì họ đã biết từ Chương 12. Chốn tiếp theo chỉ phụ thuộc vào chốn đang đứng. Nếu cọp đang ở khu vườn, thì trong $1000$ buổi tối như thế có chừng $500$ buổi cọp ở lại, và với mỗi chốn trong bốn chốn kia có chừng $125$ buổi cọp tìm đến. Con cọp giấy cũng phải làm y như vậy. Mỗi bước, cái máy chỉ cấp cho cọp một số công bằng, không hơn, vì người quay tay quay là ông Bodmur.

## Leo cầu thang

Họ bắt đầu bằng cái đã có. Đường cong hôm qua ở đây có năm bước nhảy, và mỗi bước nhảy cao bằng xác suất của một chốn. Đem chồng các độ cao ấy lên nhau thì thành cầu thang. Số công bằng là một độ cao, nằm trong bậc nào thì bậc ấy là chốn tiếp theo.

| Chốn tiếp theo | Xác suất | Các độ cao thuộc về chốn ấy | Số câu hỏi cho đến khi biết |
|---|---:|---|---:|
| khu vườn | 1/2 | 0 đến 0,5 | 1 |
| quán trà | 1/8 | 0,5 đến 0,625 | 2 |
| gác diều | 1/8 | 0,625 đến 0,75 | 3 |
| vườn quả | 1/8 | 0,75 đến 0,875 | 4 |
| bến phà | 1/8 | 0,875 đến 1 | 4 |

Với số $0{,}7712$, ông Bodmur hỏi: có dưới $0{,}5$ không? Có dưới $0{,}625$ không? Có dưới $0{,}75$ không? Có dưới $0{,}875$ không? Đến câu thứ tư thì ông biết: con cọp đến vườn quả. Độ cao nào nằm đúng ranh giới thì tính cho bậc phía trên. Hôm qua thì tính cho bậc phía dưới. Điều đó không làm thay đổi xác suất nào, vì một độ cao riêng lẻ có xác suất $0$.

![Hình 2. Các xác suất chồng lên nhau. Độ cao 0,7712 nằm trong bậc của vườn quả.](figs/02-vi.svg)

Làm thế là đúng, và với năm chốn thì cũng nhanh. Trung bình phải hỏi $\frac12\cdot1+\frac18\cdot2+\frac18\cdot3+\frac18\cdot4+\frac18\cdot4$ câu, tức là $2{,}125$ câu. Nhưng ông Bodmur nghĩ đến khách sạn của mình, nơi có nhiều phòng đến nỗi ông đếm không xuể. Với một nghìn phòng có xác suất bằng nhau, lần nào ông cũng phải leo qua chừng năm trăm phòng. Hỏi vào chính giữa thì hơn. Trong $1000$ phòng, sau câu đầu còn $500$, rồi $250$, rồi $125$, và sau mười câu thì chỉ còn một phòng. Liệu có cách nào chỉ hỏi một câu, dù có bao nhiêu chốn đi nữa?

## Mấy cây gậy trong giá để ô

Cô bé Alice mang ra năm cây gậy dài bằng nhau, mỗi chốn một cây. Cô gọi độ dài của chúng là $1$. Cộng lại, cả năm cây dài $5$. Cô định tô màu các cây gậy, sao cho mỗi chốn được đúng phần màu mà xác suất của chốn ấy đòi hỏi. Một nửa của $5$ là $2{,}5$, vậy khu vườn cần một độ dài $2{,}5$. Bốn chốn kia mỗi chốn cần $\frac58=0{,}625$.

![Hình 3. Bên trái là phần màu mỗi chốn cần. Bên phải là chính những phần màu ấy trên năm cây gậy dài 1.](figs/03-vi.svg)

Khu vườn có quá nhiều cho một cây gậy, còn những chốn kia thì quá ít. Vậy mỗi chốn trong bốn chốn ấy tô lên cây gậy của mình một đoạn $0{,}625$ bằng màu của mình. Phía trên còn trống $0{,}375$, và khu vườn lấp vào. Bốn chỗ trống như thế lấy của khu vườn $1{,}5$, và phần khu vườn giữ lại là $1$, vừa đúng một cây gậy. Bây giờ cây nào cũng đầy, và không cây nào có quá hai màu.

Oliver muốn chọn gậy bằng cái máy nhỏ vẫn chia ghế. Mặt số chỉ các số từ $0$ đến $7$. Cậu sẽ chia cho năm rồi lấy số dư. Nhưng mỗi số dư $0$, $1$, $2$ ứng với hai con số trên mặt số, còn mỗi số dư $3$, $4$ chỉ ứng với một. Vậy mỗi cây trong ba cây đầu được chọn nhiều gấp đôi mỗi cây trong hai cây sau. Tám con số thì không thể chia đều cho năm cây gậy.

## Một con số làm hai việc

Vậy họ lấy một số công bằng và nhân với $5$. Với $0{,}7712$ thì được $3{,}856$. Phần nguyên là $3$, đó là số của cây gậy. Phần còn lại, $0{,}856$, là độ cao trên cây gậy ấy. Các cây gậy mang số từ $0$ đến $4$, và gậy số $3$ là gậy của vườn quả. Từ $0{,}625$ trở xuống gậy có màu của vườn quả, trên nữa là màu của khu vườn. Vậy con cọp ở lại khu vườn.

| Số công bằng | Nhân 5 | Cây gậy | Độ cao | Chốn tiếp theo |
|---:|---:|---|---:|---|
| 0,0164 | 0,082 | 0, khu vườn | 0,082 | khu vườn |
| 0,2294 | 1,147 | 1, quán trà | 0,147 | quán trà |
| 0,7712 | 3,856 | 3, vườn quả | 0,856 | khu vườn |
| 0,1653 | 0,826 | 0, khu vườn | 0,826 | khu vườn |
| 0,8112 | 4,056 | 4, bến phà | 0,056 | bến phà |

Trên cầu thang, số $0{,}7712$ dẫn đến vườn quả, còn ở đây dẫn đến khu vườn. Chẳng có gì sai cả. Từng con số riêng lẻ có thể rơi vào những chốn khác nhau. Chỉ các xác suất là phải khớp, và chúng khớp.

![Hình 4. Đoạn từ 0 đến 1 được cắt thành năm khúc bằng nhau, mỗi khúc kéo giãn ra thành một cây gậy.](figs/04-vi.svg)

Nhìn vào trục số thì thấy ngay. Đoạn từ $0$ đến $1$ được cắt thành năm khúc bằng nhau, và mỗi khúc được kéo giãn ra thành một cây gậy. Vậy mỗi cây gậy được chọn với xác suất $\frac15$. Và trong khúc nào thì mọi độ cao cũng có khả năng như nhau. Vì thế biết trúng cây nào rồi vẫn chẳng đoán thêm được gì về độ cao. Khu vườn chiếm độ dài $2{,}5$ trên những cây gậy dài tổng cộng $5$, nên được chọn với xác suất $\frac{2{,}5}{5}=\frac12$. Mỗi chốn kia được $\frac{0{,}625}{5}=\frac18$.

## Những chỗ ngủ của con mèo

Oliver bảo như thế là gặp may, vì có đến bốn chốn giống nhau. Cậu đi tìm một ca khó hơn, và tìm thấy trên ghế xô pha. Euclid, con mèo của khách sạn, có năm chỗ ngủ. Cứ $100$ giấc thì có $28$ giấc trong giỏ, $28$ giấc trên bếp lò, $28$ giấc trên đàn piano, $8$ giấc trong va li và $8$ giấc trong mũ. Xác suất của cái giỏ là $0{,}28$, vậy giỏ cần độ dài $5\cdot0{,}28=1{,}4$, bếp lò và đàn piano cũng thế. Va li và mũ mỗi thứ cần $5\cdot0{,}08=0{,}4$.

Cái mũ chỉ có $0{,}4$. Cái giỏ lấp chỗ trống $0{,}6$ và còn giữ $1{,}4-0{,}6=0{,}8$. Thế là bây giờ chính cái giỏ cũng không đủ cho cây gậy của mình. Họ đã làm sai ở đâu chăng?

| Cây gậy được lấp | Màu của mình | Lấp thêm nhờ | Phần còn lại của bên cho |
|---|---:|---|---|
| mũ | 0,4 | giỏ cho 0,6 | giỏ 0,8 |
| va li | 0,4 | bếp lò cho 0,6 | bếp lò 0,8 |
| bếp lò | 0,8 | đàn piano cho 0,2 | đàn piano 1,2 |
| giỏ | 0,8 | đàn piano cho 0,2 | đàn piano 1 |

![Hình 5. Năm cây gậy cho các chỗ ngủ của con mèo, lần lượt từng cây. Cây cuối cùng tự đầy.](figs/05-vi.svg)

Mọi thứ vừa khít, và không thể khác được. Lúc đầu, tổng của năm độ dài là $5$. Khi một cây gậy đã đầy thì đúng một độ dài $1$ đã dùng hết, và bốn cây chưa xong có tổng là $4$. Sau cây tiếp theo, ba cây có tổng là $3$, và cứ thế. Vậy các cây chưa xong bao giờ cũng có độ dài trung bình là $1$. Nếu trong đó có cây ngắn hơn $1$ thì phải có cây khác dài hơn $1$, bằng không trung bình đã ở dưới $1$. Cây dài lúc nào cũng lấp đầy được cây ngắn. Mỗi lần như thế có thêm một cây gậy xong. Khi không còn cây nào ngắn thì cũng chẳng còn cây nào dài, và tất cả đều đầy. Với năm chốn, nhiều nhất là bốn nhát cưa.

Cây gậy nào nhận màu thứ hai xong là được cất đi ngay. Vì thế trên mỗi cây không bao giờ có quá hai màu.

::: {.verse}
**Năm cây gậy**

| Gậy này hụt, gậy kia thừa,
| Gậy thừa thì hãy đem cưa bớt phần.
| Phần cưa lấp chỗ đang cần,
| Cây nào đầy đủ cất dần một bên.
| Có khi cho bớt, hụt liền,
| Chớ lo, còn gậy cao trên vạch này.
| Trung bình vẫn một xưa nay,
| Có cây hụt, ắt có cây dư bù.
:::

## Khi nào thì đáng công

Tối ấy cái máy cho $1000$ con cọp giấy rời khu vườn, mỗi con đi một bước. Các cây gậy đưa $474$ con trở lại khu vườn, còn $142$, $142$, $129$ và $113$ con đến quán trà, gác diều, vườn quả và bến phà. Với khu vườn thì dự kiến $500$ con, độ lệch chuẩn chừng $16$; với mỗi chốn kia là $125$ con, độ lệch chuẩn chừng $10$. Cả năm số đếm đều lệch chưa đến hai lần độ lệch chuẩn.

Chỉ phải cưa một lần, trước bước đầu tiên. Sau đó mỗi bước tốn một con số và một câu hỏi, với năm chốn hay một triệu chốn cũng thế. Nhưng nếu sau mỗi bước các xác suất lại thay đổi, thì lần nào cũng phải cưa lại, và khi ấy leo cầu thang nhanh hơn. Với con cọp thì gậy rất đáng công: cọp chỉ có năm chốn để xuất phát, nên ta chuẩn bị năm bộ gậy rồi có thể cho cọp đi hàng năm trời.

## Con đường đã đi

![Hình 6. Từ năm xác suất đến năm cây gậy.](figs/06-vi.svg)

Đúng lúc ấy chuông trong bếp reo. Hai mươi vị khách muốn có túi nước nóng, tất cả đều trong khoảng từ chín đến mười giờ. Chính xác là lúc nào thì ông Bodmur đã ghi lại suốt nhiều năm, và đường cong của những giờ ấy cong queo: lên nhanh, uốn xuống, rồi thoải dần về phía mười giờ. Đường cong không có bước nhảy nên chẳng có gì để cưa. Mà trong nhà cũng không ai đọc ngược được. Làm sao tìm ra những thời điểm tuân theo một đường cong như thế?

## Bí mật toán học

Có $k$ giá trị với các xác suất $p_1,\dots,p_k$, tổng của chúng bằng $1$.

> **Cầu thang:** lấy chốn $i$ đầu tiên thỏa mãn $u<p_1+\dots+p_i$. Chốn ấy được chọn với xác suất $p_i$.
>
> **Những cây gậy:** luôn có $k$ cây gậy dài $1$ sao cho chốn $i$ chiếm tổng độ dài $k\,p_i$ và không cây nào có quá hai màu. Nhiều nhất $k-1$ nhát cưa là đủ.
>
> **Một lần gieo:** gọi $j$ là phần nguyên của $k\,u$. Khi đó
>
> $$\text{cây gậy }j,\qquad\text{độ cao }v=k\,u-j.$$
>
> Cây gậy và độ cao độc lập với nhau và đều có phân phối đều. Màu ở độ cao $v$ là giá trị cần tìm, và chốn $i$ được chọn với xác suất $\frac{k\,p_i}{k}=p_i$.

Hãy đọc $k\,p_i$ là "độ dài phần màu mà chốn $i$ cần, khi tất cả các cây gậy dài tổng cộng $k$". Gậy được đếm từ $0$, như trên mặt số. Cây gậy và độ cao chỉ độc lập một cách chính xác khi số công bằng là lý tưởng. Máy có hữu hạn trạng thái, nên nếu có rất nhiều gậy thì phần cho độ cao chỉ còn ít trạng thái. Với năm cây gậy thì chẳng hại gì. Trong sách, màu thứ hai của một cây gậy được gọi là *alias*, tiếng Anh nghĩa là bí danh, và cách làm này là phương pháp bí danh (alias method).

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Cầu thang | Các xác suất chồng lên nhau | Đọc ngược mọi danh sách xác suất |
| Gậy | Dài bằng nhau, nhiều nhất hai màu | Chỉ cần một câu hỏi |
| Độ dài trung bình 1 | Có cây hụt thì có cây dư | Biết rằng việc cưa luôn kết thúc |
| Phần nguyên và phần còn lại | Cây gậy và độ cao | Dùng một con số cho hai lần chọn |
| Số dư của mặt số nhỏ | Tám con số cho năm cây gậy | Một cái bẫy: có cây được chọn thường hơn |

## Thử nghĩ xem

1. Ba chốn có các xác suất $0{,}5$, $0{,}3$ và $0{,}2$. Trên ba cây gậy, mỗi chốn cần phần màu dài bao nhiêu? Hãy lấp đầy các cây gậy.
2. Con cọp đang ở quán trà. Từ đó cọp đến khu vườn, gác diều và bến phà với xác suất $\frac13$ mỗi chốn. Làm sao tìm chốn tiếp theo từ một số công bằng mà không cần cưa? Hãy thử với $u=0{,}7712$.
3. Sau nhát cưa đầu tiên cho con mèo, cái giỏ chỉ còn $0{,}8$. Vì sao đến cuối cùng đàn piano không thể bị hụt?

::: {.answers}
**Lời giải.** 1. Các độ dài là $1{,}5$, $0{,}9$ và $0{,}6$. Cây thứ ba nhận $0{,}6$ của mình và $0{,}4$ của chốn thứ nhất, chốn này còn $1{,}1$. Cây thứ hai nhận $0{,}9$ của mình và $0{,}1$ của chốn thứ nhất, chốn này còn $1$. 2. Chỉ cần ba cây gậy, mỗi cây một màu. Phần nguyên của $3u$ là số của chốn, và $3\cdot0{,}7712=2{,}3136$ cho số $2$ nếu đếm từ $0$: bến phà. 3. Khi mọi cây khác đã đầy thì chỉ còn một cây, và lúc ấy tổng độ dài của các cây chưa xong là $1$. Vậy cây ấy vừa khít.
:::

## Ghi chú lịch sử

**Một kỹ sư ở Johannesburg.** Cách làm với những cây gậy được Alastair Walker công bố vào tháng 9 năm 1977. Ông làm việc ở khoa Kỹ thuật điện của Đại học Witwatersrand tại Johannesburg. Bài báo dài bốn trang, nhan đề *An Efficient Method for Generating Discrete Random Variables with General Distributions*. Chữ "discrete", tức là rời rạc, ở đây có nghĩa giống như cái khay của ta: những giá trị tách rời nhau, mỗi giá trị có xác suất của mình. Về sau Michael Vose mô tả việc cưa gậy với hai danh sách, một cho cây ngắn và một cho cây dài, nhờ đó thời gian chuẩn bị tỉ lệ với số giá trị. Ngày nay người ta thường dùng dạng này.

*Nguồn: Thông tin về bài báo trong ACM Transactions on Mathematical Software 3 (3), 1977, trang 253 đến 256, crossref.org; Keith Schwarz, Darts, Dice, and Coins: Sampling from a Discrete Distribution, keithschwarz.com.*
