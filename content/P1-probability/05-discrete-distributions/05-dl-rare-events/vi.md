---
title: Nho khô và sao băng
form: 2
quote: "Cháu được năm quả nho khô là vì cháu ngồi ngay ngắn."
by: "Chị của bạn nhỏ không có quả nào"
---

Một bức thư giận dữ đáng được trả lời cẩn thận. Có người không tìm thấy quả nho khô nào trong miếng bánh vương miện của mình, còn chị của người ấy thì được năm quả. Alice và Oliver bèn nướng lại đúng chiếc bánh ấy, cũng 100 quả nho khô, và lần này hai bạn khuấy đến cong cả thìa. Rồi hai bạn cắt bánh thành 50 miếng bằng nhau, mười nhân năm, và cầm tăm lên.

"100 quả nho chia cho 50 miếng," Oliver nói, "là mỗi miếng hai quả. Khuấy thật kỹ thì miếng nào cũng như miếng nào."

![Hình 1. Chiếc bánh thứ hai, cắt thành 50 miếng. Mỗi chấm là một quả nho khô.](figs/01-vi.svg)

Nhưng không phải vậy. Sáu miếng chẳng có quả nho nào, và có một miếng tới sáu quả. Hai bạn khuấy vẫn chưa đủ kỹ chăng?

## Ai viết thư cho miếng bánh?

Hãy lấy một miếng và quên những miếng khác đi. Quả nho nằm đâu đó trong bánh, và ta giả thiết rằng khuấy kỹ thì mỗi quả rơi vào miếng nào cũng với cùng một xác suất. Như thế, xác suất để quả nho ấy nằm trong miếng của ta là $\frac1{50}$. Ta còn giả thiết các quả nho không để ý gì đến nhau. Thế là có 100 phép thử độc lập với một xác suất nhỏ, và trung bình là $100\cdot\frac1{50}=2$.

Đây chính là chuyện thư từ của truyện trước. Miếng bánh là nhà rút thăm, những quả nho là dân thị trấn, và ai cũng ít khi ghé tới. Do đó số quả nho trong miếng của ta có phân phối gần như là $\operatorname{Poisson}(2)$. Một miếng không có nho với xác suất $e^{-2}\approx0{,}135$. Trong 50 miếng, trung bình có $50\cdot0{,}135\approx6{,}8$ miếng như vậy, và các dòng khác cũng tính theo cách ấy. (Các miếng phụ thuộc vào nhau: quả nho đã nằm ở miếng này thì không còn ở miếng khác. Nhưng ở đây không sao, vì ta chỉ cộng các trung bình.)

| Số quả nho trong miếng | 0 | 1 | 2 | 3 | 4 | từ 5 trở lên |
|---|---:|---:|---:|---:|---:|---:|
| Số miếng, trung bình theo phân phối | 6,8 | 13,5 | 13,5 | 9,0 | 4,5 | 2,6 |
| Số miếng, đếm bằng tăm | 6 | 15 | 12 | 10 | 5 | 2 |

(Chiếc bánh này do máy tính gieo, theo cách lặp lại được: chạy lại đúng chương trình ấy thì lại ra đúng chiếc bánh ấy.)

![Hình 2. Năm mươi miếng bánh, xếp theo số quả nho. Vạch đậm là trung bình theo phân phối.](figs/02-vi.svg)

Thì ra một miếng không có nho chẳng phải lỗi của người làm bánh. Đã khuấy kỹ thì thường vẫn có chừng sáu, bảy miếng như thế, có khi hơn kém vài miếng. Còn một chiếc bánh mà miếng nào cũng có đúng hai quả thì sao? Xác suất để được như vậy chỉ khoảng $10^{-27}$, tức là sau dấu phẩy có 26 chữ số 0 rồi mới đến một chữ số khác. Nếu ai mời bạn một chiếc bánh như thế thì người ấy đã dùng nhíp gắp từng quả nho.

::: {.verse}
**Chiếc nhíp**

| Khuấy lên nho chạy tứ bề,
| Miếng đông bốn quả, miếng về tay không.
| Miếng nào hai quả như mong,
| Hẳn ai cầm nhíp gắp trong đêm dài.
:::

## Mỗi giờ sáu ngôi

Buổi tối, hai bạn nằm trên mái bằng của nhà rút thăm để ngắm trời. Cứ đến tháng Tám, bà thư ký lại lên đó đếm sao băng. Sau nhiều năm, bà thấy trung bình mỗi giờ có sáu ngôi. Tối nay, từ mười giờ đến mười một giờ, sẽ có mấy ngôi?

Bây giờ thì thiếu mất một thứ. Với những bức thư ta biết có 500 người, với chiếc bánh ta biết có 100 quả nho. Còn bao nhiêu ngôi sao đáng lẽ có thể băng mà không băng? Chẳng ai nói được. Ta đành cầm dao lên và cắt nhỏ giờ ấy ra.

Lấy 60 khoảng, mỗi khoảng một phút. Muốn trung bình là sáu thì trong mỗi khoảng phải có sao với xác suất $\frac6{60}=\frac1{10}$. Hai ngôi trong cùng một phút thì mô hình này không chứa nổi, nên ta cắt nhỏ hơn. Với 3600 khoảng một giây, mỗi khoảng có xác suất $\frac6{3600}=\frac1{600}$, và hầu như không bao giờ có hai ngôi trong một giây. Càng cắt nhỏ, xác suất của mỗi khoảng càng bé, số khoảng càng nhiều, còn trung bình vẫn là sáu. Ta đã biết đường này dẫn đến đâu: đến $\operatorname{Poisson}(6)$. Vì thế xác suất để có đúng sáu ngôi là $e^{-6}\cdot\frac{6^6}{6!}\approx0{,}161$. Chừng sáu giờ mới có một giờ mà số sao đúng bằng trung bình.

![Hình 3. Một giờ và sáu ngôi sao, cắt thành 12, 30 và 120 khoảng. Ở hình cắt nhỏ nhất, mỗi khoảng có nhiều nhất một ngôi.](figs/03-vi.svg)

Để làm vậy, ta đã giả thiết ba điều. Suốt đêm, xác suất không đổi. Chuyện xảy ra trong khoảng này không làm thay đổi xác suất ở khoảng khác. Và trong một khoảng rất ngắn có nhiều nhất một ngôi. Những thời điểm đến theo cách ấy gọi là một **quá trình Poisson**. Con số duy nhất của quá trình này là cường độ $\lambda$, ở đây là sáu ngôi mỗi giờ. Trong hai giờ, trung bình là 12; trong nửa giờ là 3; trong $t$ giờ là $\lambda t$. Do đó số sao băng trong $t$ giờ có phân phối $\operatorname{Poisson}(\lambda t)$.

Hai quãng thời gian không chồng lên nhau dùng những khoảng khác nhau. Vì vậy số sao từ mười đến mười một giờ không cho biết gì về số sao từ mười một đến mười hai giờ. Nhưng quãng từ mười đến mười một giờ và quãng từ mười rưỡi đến mười một rưỡi có chung ba mươi phút. Một ngôi sao rơi trong ba mươi phút ấy được đếm cho cả hai, nên hai con số này không độc lập.

## Mười phút đi pha trà

Alice muốn xuống pha trà, mất mười phút. Xác suất để cô không bỏ lỡ ngôi nào là bao nhiêu? Tính bằng khoảng một phút thì được $(\frac9{10})^{10}\approx0{,}349$. Tính bằng giây thì được $(\frac{599}{600})^{600}\approx0{,}368$, và cuối cùng là $e^{-1}$, vì trong mười phút trung bình có một ngôi. Trong $t$ giờ, trung bình là $\lambda t$, và xác suất để bầu trời vắng sao băng là

$$\mathbb{P}(\text{chưa có sao trước }t)=e^{-\lambda t}$$

| Số phút | 10 | 20 | 30 | 60 |
|---|---:|---:|---:|---:|
| Xác suất trời vắng sao băng | 0,368 | 0,135 | 0,050 | 0,002 |

Đây chính là chiếc ghế dài trong truyện thứ hai của chương, chỉ có điều các buổi sáng ngắn vô cùng. Quãng đợi này không nhớ gì. Ai đã căng mắt nhìn vào bóng tối nửa giờ mà không gặp may, người ấy cũng chẳng gần ngôi sao tiếp theo hơn một người vừa mới trèo thang lên.

Alice đi, và còn đang ở trên thang đã nghe Oliver reo lên.

Một đêm như thế trông ra sao? Buổi chiều Oliver đã vẽ thử một đêm theo trí tưởng tượng: 19 ngôi sao trong bốn tiếng đồng hồ. Bà thư ký đặt bên cạnh những ghi chép của bà về một đêm có thật, cũng 19 ngôi.

![Hình 4. Hai đêm, mỗi đêm 19 ngôi sao băng trong bốn tiếng đồng hồ. Một đêm vẽ theo tưởng tượng, một đêm lấy từ ghi chép của bà thư ký. Chỉ vị trí từ trái sang phải mới có nghĩa. Ngôi sao nằm cao hay thấp thì không nói lên điều gì.](figs/04-vi.svg)

Đêm ở trên là đêm tưởng tượng. Oliver đã cẩn thận không cho ngôi sao nào đến quá gần ngôi khác, cứ như thể chúng giữ phép lịch sự. Ở đêm bên dưới, có hai ngôi đến cách nhau chưa đầy mười lăm giây, và có lúc suốt 34 phút không có gì. Ngẫu nhiên tạo ra chỗ dày và chỗ trống. Muốn tránh những chỗ ấy thì các ngôi sao phải biết ý mà tránh nhau. (Đêm này và tháng ở dưới cũng do máy tính gieo.)

## Ba vương miện ở phố Cầu

Cuối tháng, ngoài chợ có lời bàn tán. Trong 30 buổi sáng, phố Cầu được làm vua những ba lần! Mà trung bình mỗi phố chỉ có $0{,}6$ lần. Có người còn trông thấy một ông phố Cầu ở gần chiếc bình, tay ôm một cái gói.

Ta hãy tính. Với một phố được chọn từ trước khi tháng bắt đầu, xác suất có từ ba vương miện trở lên là $0{,}0217$, tức là khoảng 46 tháng mới có một tháng. Thế là lạ. Nhưng trước khi tháng bắt đầu có ai chọn phố Cầu đâu. Người ta bàn tán về phố ấy vì phố ấy có ba vương miện, và phố nào khác được ba lần thì cũng bị bàn tán y như vậy.

Có tất cả 50 phố. Mỗi tháng, trung bình có $50\cdot0{,}0217\approx1{,}1$ phố được từ ba vương miện trở lên. Còn xác suất để ở đâu đó trong thị trấn có ít nhất một phố như thế là 0,72. (Các phố chia nhau cùng 30 vương miện nên không độc lập. Vì vậy ở đây không được cứ thế mà nhân, và con số cuối này cần một phép đếm dài hơn. Máy tính đã đếm, còn ta thì tin kết quả ấy.) Nghĩa là cứ mười tháng thì khoảng bảy tháng có một phố nào đó được ba lần.

![Hình 5. Một tháng và 50 phố. Mỗi ô vuông là một phố, với những vương miện phố ấy được nhận.](figs/05-vi.svg)

Một điều hiếm không còn hiếm nữa, nếu ta nhìn vào nhiều nơi rồi mới chỉ tay vào nơi điều ấy xảy ra. Nếu những người ở chợ muốn biết thêm về phố Cầu, họ phải nói tên phố ấy trước, rồi sang tháng sau hãy đếm.

## Khi nho khô dính vào nhau

Thế thì chỗ dày nào cũng chỉ là ngẫu nhiên sao? Không hẳn, và ta đã biết một dấu hiệu để nhận ra: trong phân phối này, trung bình và phương sai bằng nhau. Ở chiếc bánh của hai bạn, trung bình là 2 và 50 con số có phương sai 1,88. Thế là hợp.

Bây giờ giả sử Oliver quên để ráo nho, và nho dính vào nhau thành từng cục mười quả. Mười cục rơi vào 50 miếng. Trung bình vẫn là 2, nhưng khoảng 41 miếng không có quả nào, còn số ít miếng kia có mười quả hoặc hơn. Giờ đến phương sai. Số cục trong một miếng có phân phối $\operatorname{Bin}(10,\frac1{50})$, với phương sai $10\cdot\frac1{50}\cdot\frac{49}{50}=0{,}196$. Mỗi cục tính là mười quả, nên mọi độ lệch so với trung bình lớn gấp mười, còn bình phương của chúng lớn gấp 100. Kết quả là 19,6.

Chỉ do ngẫu nhiên thôi thì hai con số ấy có thể chênh nhau bao nhiêu? Máy tính đã nướng 20 000 chiếc bánh khuấy kỹ, mỗi chiếc 100 quả nho. Cứ 100 chiếc thì khoảng 97 chiếc có phương sai từ 1,2 đến 2,8, và chưa lần nào phương sai lên gần 19,6. Nếu phương sai vượt xa khoảng ấy thì có lẽ mọi thứ đã đến theo nhóm. Nếu nhỏ hơn hẳn thì có lẽ đã có bàn tay cầm nhíp.

![Hình 6. Một chiếc bánh có 100 quả nho rời và một chiếc bánh có mười cục, mỗi cục mười quả. Cả hai đều có trung bình hai quả mỗi miếng.](figs/06-vi.svg)

Đây là một dấu hiệu, chưa phải là chứng minh. Khi các con số rất không hợp, ta ngờ rằng có một giả thiết sai, tuy thỉnh thoảng chỉ do ngẫu nhiên cũng ra như thế. Còn khi chúng hợp, ta vẫn chưa biết vì sao hợp. Một chiếc bánh nướng xong mới được nhắm mắt thả từng quả nho lên mặt cũng có cùng phân phối như chiếc bánh được khuấy.

Hai bạn viết cho cậu bé: "Thưa quý ông, trong một chiếc bánh khuấy kỹ, cứ 50 miếng thì có sáu hoặc bảy miếng không có quả nho nào. Chúng tôi rất tiếc rằng một trong số đó đã về tay ông." Bà thư ký đọc rồi bảo viết thế thì đúng, nhưng chẳng an ủi được ai. Thế là hai bạn bỏ thêm vào phong bì một quả nho khô.

## Con đường đã đi

![Hình 7. Các bước của truyện này, từ chiếc bánh đến 50 phố.](figs/07-vi.svg)

::: {.verse}
**Vương miện thứ ba**

| Ba lần một phố làm vua,
| Người người xúm lại như mùa hội xuân.
| Năm mươi phố, tháng xoay vần,
| Thường thì có phố ba lần đấy thôi.
| Nghi ai, nói trước cho rồi,
| Đừng xem xong sổ mới ngồi gọi tên.
:::

Lúc này chiếc giỏ của bà thư ký đã đầy có ngọn. Ai cũng nghe nói ở nhà rút thăm người ta biết tính. Xác suất gieo được hai mặt sáu là bao nhiêu? Bao lâu tôi mới câu được con cá đầu tiên? Trong bảy người thì mấy người là của phố tôi? Bà đã có trong tay mấy loại phân phối, thư thì nằm lẫn lộn, và chẳng bức nào ghi mình cần phân phối nào. Làm sao nhận ra?

## Bí mật toán học

> **Đồ vật rơi vào các chỗ.** Ném $n$ đồ vật vào $m$ chỗ, độc lập với nhau, chỗ nào cũng có cùng xác suất. Số đồ vật ở một chỗ có phân phối $\operatorname{Bin}(n,\frac1m)$. Nếu $m$ lớn, phân phối ấy gần như là $\operatorname{Poisson}(\frac nm)$.
>
> **Quá trình Poisson với cường độ $\lambda>0$.** Cắt mỗi đơn vị thời gian thành $n$ khoảng. Trong mỗi khoảng có một sự kiện với xác suất $\frac\lambda n$, độc lập với các khoảng khác. Gọi $N(t)$ là số sự kiện cho đến thời điểm $t>0$, và $T$ là thời điểm của sự kiện đầu tiên. Khi $n\to\infty$,
>
> $$\mathbb{P}(N(t)=k)\to e^{-\lambda t}\,\frac{(\lambda t)^k}{k!},\qquad \mathbb{P}(T>t)\to e^{-\lambda t}$$
>
> Số sự kiện trong những quãng thời gian không chồng lên nhau là độc lập.
>
> **Nhiều chỗ.** Nếu ở mỗi chỗ trong $m$ chỗ, một điều xảy ra với xác suất $q$, thì số chỗ có điều ấy xảy ra có trung bình $mq$, dù các chỗ có độc lập hay không.

Cách đọc các ký hiệu: mũi tên nghĩa là "tiến tới". Giới hạn thứ nhất là luật biến cố hiếm trong truyện trước: cho đến thời điểm $t$ có chừng $nt$ khoảng nhỏ, và trung bình là $nt\cdot\frac\lambda n=\lambda t$. Giới hạn thứ hai là dòng $k=0$ của giới hạn ấy. Nếu một khoảng bị mép của quãng thời gian cắt đôi thì cũng không sao, vì xác suất của khoảng ấy tiến tới 0. Chương 6 sẽ xét riêng quãng đợi $T$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Đồ vật rơi vào các chỗ | Nho khô trong các miếng bánh | Đếm mà không cần danh sách tên |
| Các khoảng | Một giờ, cắt ngày càng nhỏ | Tìm phân phối khi chỉ biết cường độ |
| Trời vắng sao $e^{-\lambda t}$ | Mười phút đi pha trà | Xác suất để một thời gian không có gì đến |
| Chỗ dày là chuyện thường | Hai ngôi liền nhau, rồi 34 phút trống | Không đi tìm lý do cho mọi chỗ dày |
| Nhiều chỗ | 50 phố, một phố có ba vương miện | Nói tên chỗ trước rồi hãy đếm |
| Trung bình và phương sai | Nho khô dính thành cục | Phát hiện ra nhóm, nhưng không chứng minh được lý do |

## Thử nghĩ xem

1. Trong một văn bản dài, trung bình cứ hai trang có một lỗi in, theo đúng mô hình các khoảng. Xác suất để bốn trang liền nhau không có lỗi nào là bao nhiêu?
2. Ở một thành phố có 365 phố, mỗi ngày mỗi phố bị mất điện với xác suất $\frac1{1000}$. Có người nói: "Một phố mất điện là chuyện hiếm, nên ở thành phố này hầu như không bao giờ có." Bạn trả lời thế nào?
3. Sau bữa tiệc, có người đếm vụn bánh dưới 100 chiếc ghế. Trung bình là 4, phương sai là 30. Có thể nào vụn bánh rơi độc lập với nhau, chỗ nào cũng cùng xác suất không?

::: {.answers}
**Lời giải.** 1. Trung bình của bốn trang là $4\cdot\frac12=2$, nên xác suất là $e^{-2}\approx0{,}135$. 2. Với một phố thì đúng, vì khoảng ba năm mới có một lần. Nhưng mỗi ngày, trung bình cả thành phố có $365\cdot\frac1{1000}=0{,}365$ phố mất điện, tức là cứ ba ngày thì hơn một lần. 3. Rất khó tin. Nếu vụn bánh rơi độc lập thì phương sai phải gần 4. Do ngẫu nhiên, phương sai có thể là 3 hay 5, nhưng hầu như không bao giờ là 30. Con số ấy cho thấy có nhóm: dưới vài chiếc ghế, có người đã ngồi ăn bánh mì.
:::

## Ghi chú lịch sử

**Tấm bản đồ phía nam London.** Trong Chiến tranh thế giới thứ hai, nhiều người ở London tin rằng bom bay rơi thành từng cụm. Sau chiến tranh, R. D. Clarke, làm việc ở một công ty bảo hiểm, công bố một phép thử dài đúng một trang. Ông lấy 144 kilômét vuông ở phía nam thành phố, chia thành 576 ô bằng nhau và đếm được 537 quả bom. Theo phân phối Poisson, phải có 226,74 ô không có quả nào, 211,39 ô có một, 98,54 ô có hai, 30,62 ô có ba và 7,14 ô có bốn. Đếm thật thì được 229, 211, 93, 35 và 7, và thêm đúng một ô có từ năm quả trở lên. Clarke viết rằng sự trùng khớp ấy không ủng hộ niềm tin vào các cụm bom.

*Nguồn: R. D. Clarke, "An Application of the Poisson Distribution", Journal of the Institute of Actuaries 72 (1946), trang 481.*
