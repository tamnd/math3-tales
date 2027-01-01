---
title: Buổi sáng sau phiên chợ lớn
form: 2
quote: "Chúng tôi có khoảng 26 480 anh em. Chữ khoảng là tôi đấy."
by: "Chiếc bánh cuối cùng của phiên chợ"
---

Mười nghìn khách đã đến phiên chợ lớn, mà cả chợ không có lấy một chỗ gửi áo. Một người nhìn quanh, thấy bàn đinh có những chiếc đinh đồng rất đẹp, bèn treo áo khoác lên đó. Từ lúc ấy ai cũng biết phải treo áo ở đâu. Sáng ra, áo đã theo khách về hết, còn đinh ở cả mười hai tầng thì cong về cùng một phía.

Ông quản chợ đứng trước bàn đinh, ăn bánh mật ong. Trong 26 480 chiếc bánh còn lại 1604 chiếc, vậy là khách đã ăn 24 876 chiếc, tính ra mỗi người 2,49 chiếc. Con số ấy nằm gọn trong tấm lưới từ 2,11 đến 2,69, và đáng lẽ ông đã được một buổi sáng vui vẻ. Nhưng đinh đã cong thì đống cát cũng méo, ông bảo, mà cát lấy từ một đống méo thì ai mua. Ông định cưa bàn đinh làm củi. Alice xin ông một tiếng đồng hồ. Một tiếng kéo dài thành cả buổi sáng, và trong buổi sáng ấy họ làm ba thí nghiệm. Hai thí nghiệm sau thì bạn làm được ở nhà.

## Phòng thí nghiệm

### Thí nghiệm thứ nhất: bàn đinh sau đêm treo áo

Hạt cát gặp một chiếc đinh cong thì chỉ rẽ phải với xác suất 1/10, còn rẽ trái với xác suất 9/10. Các tầng đinh vẫn độc lập với nhau, vì chẳng chiếc đinh nào biết trước đó hạt cát đã rẽ ra sao.

Với mười hai tầng, đống cát trông thật thảm hại. Xác suất để một hạt không rẽ phải lần nào là $0{,}9^{12}=0{,}28$, nên hơn một phần tư số cát nằm trong ô 0. Bên trái ô 0 không còn ô nào nữa, trong khi ngọn đồi có cùng trung bình và cùng độ lệch chuẩn thì vẫn kéo dài sang đó. Oliver đồng ý với ông quản chợ rằng đinh cong thì cát méo. Alice lại tìm được một hộp đinh dự trữ, cũng bị áo khoác treo cho cong y như thế. Nếu đóng thêm nhiều tầng đinh nữa bên dưới thì sao?

Trước hết phải nói rõ khi nào một đống cát được coi là ngọn đồi. Ta xét lần lượt từng ô, tính xác suất để một hạt nằm trong ô ấy hoặc trong các ô bên trái. Rồi ta lấy phần diện tích dưới ngọn đồi ở bên trái điểm bằng số của ô cộng $\frac12$, như ở 11.7. Nếu ở ô nào hai con số cũng chênh nhau không quá 0,02 thì đống cát đạt. Chênh như thế nghĩa là 20 hạt trong 1000 hạt. Con số 20 là do ta chọn, và ai bán cát cho thợ đồng hồ thì có thể đòi ít hơn. Ngoài ra, bàn đinh phải có ít nhất mười hai tầng như hiện nay. Với một tầng thì chỉ có hai ô, mà hai con số thì có thể tình cờ khớp với ngọn đồi: một tầng đinh cong chỉ chênh 0,009, nhưng chẳng ai gọi hai cột ấy là ngọn đồi.

*Kể từ mười hai tầng, phải lên bao nhiêu tầng thì bàn đinh cong mới đạt?* Bạn hãy viết ra một con số, hoặc mấy chữ "không bao giờ", rồi mới đọc tiếp.

::: {.play #bent-pins}
![Hình 1. Bàn đinh có mười hai tầng đinh cong. Các cột là xác suất của từng ô, đường đứt nét là ngọn đồi có cùng trung bình và cùng độ lệch chuẩn.](figs/01-vi.svg)

Nếu làm trên giấy thì bạn cần hai con số, chúng tôi đã tính sẵn: với 12 tầng, độ chênh lớn nhất là $0{,}045$, với 48 tầng là $0{,}026$. Vậy số tầng gấp bốn thì độ chênh còn hơn một nửa một chút. Từ đây bạn có thể tính như ở 11.8, nơi độ chênh giảm theo $\frac1{\sqrt n}$. Với $n$ nào thì $0{,}026\cdot\sqrt{\frac{48}n}$ xuống đến $0{,}02$? Trên màn hình, bạn còn thử được đinh thẳng, và đinh có xác suất rẽ phải 1/4 hay 1/25. Đáp số ở cuối phần câu đố.
:::

### Thí nghiệm thứ hai: ba mươi dải giấy trên dây phơi

Bạn cần mười con xúc xắc, một cuộn giấy in hóa đơn, một cái kéo và một sợi dây phơi với ba mươi chiếc kẹp. Nếu kiên nhẫn thì một con xúc xắc cũng đủ.

1. Gieo mười con xúc xắc rồi cộng lại. Tổng là bao nhiêu thì cắt một dải giấy dài bấy nhiêu cm.
2. Làm như thế ba mươi lần.
3. Kẹp các dải giấy cạnh nhau lên dây theo thứ tự độ dài, dải ngắn nhất ở bên trái.

Dải ngắn nhất có thể có dài 10 cm, dải dài nhất có thể có dài 60 cm. Bạn hãy đoán trước khi cắt: trong ba mươi dải của bạn, dải dài nhất sẽ dài bao nhiêu? Và các đầu dưới sẽ vẽ nên đường gì?

Nếu mỗi dải chỉ dùng một con xúc xắc thì dễ trả lời. Sáu độ dài có xác suất như nhau, trung bình mỗi độ dài có năm dải, nên các đầu giấy làm thành cầu thang sáu bậc đều. Với mười con thì trung bình là 35, và độ lệch chuẩn là $\sqrt{10\cdot\frac{35}{12}}=5{,}40$, vì một con xúc xắc có phương sai $\frac{35}{12}$. Dưới đây là điều ta trông đợi, và những gì một chiếc máy với điểm xuất phát cố định đã gieo cho trang này (chạy lại từ điểm ấy thì máy gieo ra đúng những số này):

| Độ dài của dải giấy | Trông đợi trong 30 dải | Sáng nay |
|---|---:|---:|
| 29 cm trở xuống | 4,7 | 5 |
| 30 đến 40 cm | 20,6 | 23 |
| 41 cm trở lên | 4,7 | 2 |
| dải ngắn nhất | 24,1 cm | 23 cm |
| dải dài nhất | 45,9 cm | 45 cm |

![Hình 2. Bên trái: các dải của một con xúc xắc, mỗi độ dài năm dải, đúng như trông đợi. Bên phải: ba mươi dải của mười con xúc xắc sáng nay. Đường cong màu cam là độ dài trông đợi theo ngọn đồi có trung bình 35 và độ lệch chuẩn 5,40. Hai hình có tỉ lệ khác nhau.](figs/02-vi.svg)

Ông quản chợ đã đoán dải dài nhất là 58. Muốn có một dải 60 cm thì phải được mười mặt sáu, và xác suất của việc ấy là 1 phần 60 466 176. Nếu sáng nào bạn cũng treo ba mươi dải giấy thì trung bình phải đợi khoảng 5500 năm.

Bây giờ hãy nhìn đường viền của các đầu giấy. Ở khoảng giữa, đường ấy gần như nằm ngang, vì rất nhiều dải dài xấp xỉ nhau. Ở hai bên thì cong hẳn đi, vì ở đó các dải thưa hơn và khác nhau nhiều hơn. Hãy lấy dải thứ mười. Trong ba mươi dải có mười dải không dài hơn dải này, tức là một phần ba. Dưới ngọn đồi, một phần ba diện tích nằm bên trái số $-0{,}43$, nên ta trông đợi dải thứ mười dài khoảng $35-0{,}43\cdot5{,}40=32{,}7$ cm. Sáng nay dải ấy dài 32 cm. Với con dốc của 11.2, ta đi từ độ dài rồi đọc ra phần, chẳng hạn một phần ba. Với dây phơi, ta đi từ phần rồi đọc ra độ dài. Vẫn là một đường cong, chỉ đổi chỗ hai chiều cho nhau.

### Thí nghiệm thứ ba: hai mươi tấm lưới giăng bắt một sự thật đã biết

Bạn cần 25 đồng xu, một cái cốc và giấy kẻ ô. Ở 11.7, tấm lưới cho số bánh được quăng ra để tìm một con số không ai biết. Trong bếp thì ta sướng hơn, vì ta biết trước sự thật: đồng xu ra mặt ngửa với xác suất 1/2.

1. Kẻ một đường dài ghi số mặt ngửa từ 0 đến 25, mỗi số một ô. Vạch một đường dọc từ trên xuống dưới ở chỗ $12{,}5$, đó là sự thật, rồi lấy một dải giấy che đi.
2. Xóc 25 đồng xu, đổ ra và đếm mặt ngửa. Con số này có độ lệch chuẩn $\sqrt{25}/2=2{,}5$. Vì thế bạn vẽ một tấm lưới từ $1{,}96\cdot2{,}5=4{,}9$ ô bên trái con số của mình đến $4{,}9$ ô bên phải.
3. Vẽ tấm lưới kế tiếp ngay bên dưới, cho đến khi đủ hai mươi tấm.

Trong hai mươi tấm, bao nhiêu tấm sẽ bắt trượt sự thật? Bạn hãy ghi lại điều mình đoán. Sau đó nhìn hai mươi tấm lưới, khi sự thật vẫn còn bị che, và thử nói xem tấm nào sai.

Nhìn thế thì không thể biết được, và dải giấy che là để cho bạn thấy điều đó. Phải bỏ dải giấy ra, những tấm bắt trượt mới lộ mặt. Sáng nay chỉ có một tấm, tấm thứ tư. Tấm ấy được 18 mặt ngửa và trải từ 13,1 đến 22,9. Chẳng ai xóc cốc sai cách cả.

![Hình 3. Hai mươi tấm lưới, mỗi tấm 25 đồng xu, do một chiếc máy với điểm xuất phát cố định gieo ra. Chấm tròn là số mặt ngửa. Đường dọc ở 12,5 là sự thật, và có một tấm lưới bắt trượt.](figs/03-vi.svg)

Tấm lưới bắt được sự thật khi có từ 8 đến 17 mặt ngửa. Cộng các xác suất đúng lại thì được 0,957. Vậy cứ 23 tấm thì khoảng một tấm trượt, và trong 100 buổi sáng thì 41 buổi cả hai mươi tấm đều trúng. Với khách thật thì chẳng có ai đến bỏ dải giấy che ra. Ta biết phương pháp đúng bao nhiêu lần trong một trăm, còn hôm nay có đúng hay không thì ta không biết.

## Câu đố

1. Những con số nào sau đây có phân phối gần với ngọn đồi? (a) Tổng của 100 con xúc xắc. (b) Số lớn nhất trong 100 con xúc xắc. (c) Số con ra mặt sáu trong 100 con. (d) Con số trên một con xúc xắc, nhân với 100.
2. Ông quản chợ có 389 xu trong ngăn kéo. Ông gieo 100 con xúc xắc, cứ mỗi chấm phải trả một xu. Bao lâu thì có một lần không đủ tiền? (Một con xúc xắc có trung bình 3,5 và phương sai $\frac{35}{12}$. Phần diện tích dưới ngọn đồi ở bên phải 2,31 là 0,0104.)
3. Bao nhiêu phần khách dắt chó theo? Ông quản chợ biết chắc là không quá một phần mười. Ông muốn sai không quá 3 điểm phần trăm, với độ tin cậy 95%. Ở 11.7, tờ báo phải hỏi 1068 người mới được như thế. Ông phải hỏi bao nhiêu người?
4. Một người thư ký cộng 1200 món tiền, và trước khi cộng, anh làm tròn từng món đến xu. Mỗi sai số làm tròn rơi vào chỗ nào giữa $-\frac12$ và $\frac12$ xu cũng dễ như nhau, nên sai số ấy có trung bình 0 và phương sai $\frac1{12}$. Tổng của anh sai nhiều nhất là bao nhiêu? Còn thường thì sai chừng nào?
5. Một chiếc máy cho ra số ngẫu nhiên từ 0 đến 1, chỗ nào cũng dễ như nhau. Có người cần những con số theo ngọn đồi. Anh ta cộng mười hai số ngẫu nhiên rồi trừ 6. Kết quả có trung bình và độ lệch chuẩn bao nhiêu? Những số nào chiếc máy này không bao giờ cho ra được, dù ngọn đồi thì có thể?
6. Alice và Oliver mỗi người gieo 100 đồng xu. Lấy số mặt ngửa của Alice trừ số mặt ngửa của Oliver thì hiệu có độ lệch chuẩn bao nhiêu? Và xác suất để hai người được số mặt ngửa bằng nhau là khoảng bao nhiêu?
7. Chuyến phà ra chợ có 300 ghế mà bán 320 vé, vì mỗi người mua vé chỉ đến với xác suất 9/10, độc lập với những người khác. Bao lâu thì có một chuyến thiếu ghế? Vào ngày hội khiêu vũ, toàn bộ vé được bán cho các đôi. Hai người cùng đến hoặc cùng ở nhà. Khi ấy có gì thay đổi?
8. Một hũ mật ong giá 100 xu. Mỗi ngày người ta gieo một đồng xu, và giá được nhân với 1,1 hoặc chia cho 1,1. Sau 100 ngày, giá có theo ngọn đồi không? Nếu không thì cái gì theo?

![Hình 4. Câu đố 7. Mỗi ô vuông là một tấm vé, ô trắng là người ở nhà. Bên trái, ai nấy tự quyết định. Bên phải, vé thuộc về các đôi. Cả hai ngày đều có 286 người đến.](figs/04-vi.svg)

::: {.answers}
**Lời giải.**

1. (a) và (c). Số con ra mặt sáu cũng là một tổng: mỗi con góp 1 hoặc 0. Trung bình là $16{,}7$ và phương sai là $100\cdot\frac16\cdot\frac56=13{,}9$, nên độ lệch chuẩn là $3{,}73$. Quy tắc ở 11.3 đòi phương sai ít nhất là 10, và ở đây phương sai lớn hơn thế. Còn (b) không phải là tổng, và hầu như lúc nào cũng bằng 6. Còn (d) chỉ do một lần gieo mà ra và chỉ có sáu giá trị.
2. Trung bình là 350 và độ lệch chuẩn là $\sqrt{100\cdot\frac{35}{12}}=17{,}08$. Tính cả nửa bước thì $(389{,}5-350)/17{,}08=2{,}31$. Vậy khoảng 1% trường hợp là thiếu tiền. Xác suất đúng là 0,0103.
3. Một câu trả lời có hoặc không có độ lệch chuẩn $\sqrt{p(1-p)}$. Khi $p$ không quá $0{,}1$, con số này không quá $\sqrt{0{,}1\cdot0{,}9}=0{,}3$, nhỏ hơn $\frac12$. Từ $1{,}96\cdot0{,}3/\sqrt n\le0{,}03$ suy ra $n\ge384{,}2$, nên hỏi 385 khách là đủ.
4. Nhiều nhất là 600 xu, nếu sai số nào cũng lớn hết cỡ và cùng về một phía. Phương sai của tổng là $1200\cdot\frac1{12}=100$, nên độ lệch chuẩn là 10 xu. Trong khoảng 95% trường hợp, tổng sai chưa đến 20 xu.
5. Trung bình là $12\cdot\frac12-6=0$, phương sai là $12\cdot\frac1{12}=1$ với số $\frac1{12}$ của câu 4, nên độ lệch chuẩn là 1. Tổng của mười hai số như thế nằm giữa 0 và 12, nên chiếc máy không bao giờ cho ra số dưới $-6$ hay trên 6. Ngọn đồi thì có, khoảng hai lần trong một tỉ lần. Vì thế không được dùng chiếc máy này cho những biến cố hiếm.
6. Với những số độc lập, phương sai cộng lại, kể cả khi ta lấy hiệu. Vậy phương sai là $25+25=50$ và độ lệch chuẩn là $7{,}07$. Hiệu bằng 0 ứng với cột ở chính giữa, cao khoảng $0{,}399/7{,}07=0{,}056$. Cứ 18 lần thì khoảng một lần. Giá trị đúng là 0,0563.
7. Trung bình là 288 và độ lệch chuẩn là $\sqrt{320\cdot0{,}9\cdot0{,}1}=5{,}37$. Tính cả nửa bước thì $(300{,}5-288)/5{,}37=2{,}33$, và ngọn đồi cho $0{,}010$. Xác suất đúng là $0{,}007$. Ở đây phần đuôi không khít lắm, như 11.8 đã nhắc. Với 160 đôi thì trung bình vẫn là 288 người, nhưng chỉ còn 160 số hạng độc lập, mỗi số hạng góp 2 hoặc 0. Độ lệch chuẩn là $2\sqrt{160\cdot0{,}9\cdot0{,}1}=7{,}59$. Thiếu ghế khi có từ 151 đôi trở lên đến phà, và xác suất đúng của việc ấy là $0{,}036$. Vẫn từng ấy vé mà thiếu ghế thường xuyên gấp năm lần.
8. Không. Nếu đồng xu đã ra $H$ mặt ngửa và $T$ mặt sấp thì giá là $100\cdot1{,}1^{H-T}$. Tổng nằm trên số mũ, và ngọn đồi ở đó, với trung bình 0 và độ lệch chuẩn $\sqrt{100}=10$. Lên một độ lệch chuẩn thì giá là $100\cdot1{,}1^{10}=259$ xu, xuống một độ lệch chuẩn thì còn $39$ xu. Lên thì được 159, xuống chỉ mất 61, nên giá có cái đuôi dài ở bên phải. Lôgarit của giá mới theo ngọn đồi.

*Những chiếc đinh cong.* Từ 79 tầng trở đi thì đống cát đạt. Tính trên giấy được $48\cdot\left(\frac{0{,}026}{0{,}02}\right)^2=81$, đoán thế là giỏi. Đinh thẳng thì đạt ngay ở mức tối thiểu 12 tầng. Với xác suất 1/4 cần 16 tầng, và với xác suất 1/25 cần 246 tầng.
:::

## Sổ tay của cả chương

Ông quản chợ giữ bàn đinh lại. Ông đặt thêm 67 tầng đinh và viết lên bảng giá: *Cong là cố ý.* Trong lúc ông đóng đinh, Alice chép cả chương vào một trang giấy.

| Câu chuyện | Câu hỏi | Điều ta viết ra | Cần để ý |
|---|---|---|---|
| Bàn đinh | Nhiều số nhỏ cộng lại thành gì? | $Z_n=\dfrac{S_n-n\mu}{\sigma\sqrt n}$ gần như có phân phối chuẩn | Các số hạng phải độc lập |
| Con dốc | Khi nào hai phân phối gần nhau? | Xác suất của "không quá $x$" tiến lại gần nhau, ở mọi chỗ mà giới hạn không nhảy | Phân phối gần nhau chưa phải là các con số gần nhau |
| Đồng xu | Xác suất được đúng số ở giữa? | Khoảng $0{,}399$ chia cho độ lệch chuẩn | Con số dễ gặp nhất vẫn có thể hiếm |
| Móc áo | So một thứ đơn giản hơn được không? | Nếu các hàm $\mathbb E[e^{tX}]$ gần nhau thì các phân phối gần nhau | Có phân phối không có hàm ấy |
| Chiếc hộp | Sao lại là đường cong này? | Co lại nhiều lần thì chỉ còn trung bình và phương sai | Phân phối xiên cần nhiều số hạng hơn |
| Chiếc xe | Các số hạng có phải giống nhau không? | Không cần, miễn là không số hạng nào và không cú nhảy hiếm nào quyết định tất cả | Đốm sáng của đèn lồng không có trung bình, cũng không có ngọn đồi |
| Đơn hàng | Bao nhiêu thì đủ? | Trung bình $\pm1{,}96\cdot$ sai số chuẩn | 95% là của phương pháp |
| Tấm biển | Ngọn đồi khít đến đâu? | Độ chênh không quá $0{,}4748$ nhân hệ số hình dáng, chia cho $\sqrt n$ | Độ chênh nhỏ chưa nói gì nhiều về biến cố hiếm |

::: {.verse}
**Sau phiên chợ**

| Chợ tan, áo đã theo người,
| Đinh còn cúi xuống như lời chào ai.
| Cát rơi hết buổi sớm mai,
| Phần nhiều sang trái, một vài bên kia.
| Mười hai tầng, méo một rìa,
| Đóng thêm tầng nữa, sẽ lìa dáng xưa.
| Hạt rơi quên lối, tựa mưa,
| Mà đồi vẫn mọc như chưa quên gì.
:::

## Cánh cửa tiếp theo

Đến trưa chỉ còn lại người bán biển. Anh vẫn ngồi trên xe. Tối nào anh cũng ghi vào cuốn sổ nhỏ xem hôm ấy đắt hàng hay ế, và anh cho Alice xem hai mươi ngày gần nhất. Cô đếm được mười hai ngày đắt hàng và tám ngày ế. Với ngọn đồi thì biết thế là đủ, vì một tổng không quan tâm các số hạng đến theo thứ tự nào. Ta có thể xáo các lượt quay của vòng quay như xáo bài mà chẳng ai nhận ra.

Alice chép những ngày của người bán biển ra giấy rồi xáo lên, và cô nhận ra ngay. Trong sổ, ngày đắt hàng đứng với ngày đắt hàng, ngày ế đứng với ngày ế. Sau một ngày đắt hàng thì người ta vui, anh bảo, mà người vui thì bán được hàng. Còn sau một ngày ế thì chính anh cũng chẳng muốn mua của mình.

![Hình 5. Hai mươi ngày của người bán biển. Hàng trên là thứ tự trong sổ, hàng dưới là những ngày ấy sau khi xáo. Vòng tròn tô kín là một ngày đắt hàng.](figs/05-vi.svg)

Cho tới giờ, lần gieo nào cũng quên lần trước đó. Nếu bước tiếp theo phụ thuộc vào bước vừa rồi thì sao?
