---
title: Đêm của những ngọn đèn bằng đường
form: 2
quote: "Ngọn đèn tròn một tuổi thì được bánh. Họ nhà tôi thì phải đứng trên bánh."
by: "Cây nến bên cửa sổ"
---

Ông thanh tra hỏi câu ấy lúc đã nằm xuống, và chưa ai kịp trả lời thì ông đã ngủ. Ngọn đèn trên cửa và cây nến bên cửa sổ, thay sớm thứ nào thì đáng tiền? Lúc ấy đã quá chín giờ. Mọi cánh cửa trong thị trấn đều đóng, chẳng ai về nhà được nữa.

"Mình thử xem sao," cô bé Alice thì thầm. "Nhưng phải thật khẽ."

Họ vào bếp và chỉ lấy những thứ không gây tiếng động: đường, bút chì và giấy. Đường ở quán trà là một tảng to, nên Oliver phải tự cưa ra từng viên vuông. Tiếng cưa không đánh thức được ông thanh tra, nên được xếp vào loại khẽ. Trang này kể lại đêm hôm ấy họ đã làm gì, để bạn cũng làm được.

## Phòng thí nghiệm

### Thí nghiệm thứ nhất: những ngọn đèn bằng đường

Bạn cần $60$ viên đường vuông, một cây bút chì, một cái khay và một tấm khăn để tung đường lên đó. (Dùng xúc xắc cũng được.) Mỗi viên đường, bạn đánh dấu chữ thập vào một mặt. Từ giờ mỗi viên là một ngọn đèn, và mỗi lượt là một tháng.

1. Tung tất cả các viên đường. Viên nào ngửa mặt có dấu chữ thập là đã gặp tai nạn. Lấy viên ấy ra.
2. Đếm số viên còn lại, ghi vào giấy, rồi tung tiếp.
3. Làm như thế mười hai lượt.

Trước khi bắt đầu, hãy đoán hai con số. Sau bốn lượt, trong $60$ viên còn bao nhiêu viên? Và trong những viên còn lại lúc ấy, bao nhiêu phần sẽ sống qua bốn lượt *nữa*?

Viên đường có sáu mặt, nên mỗi lượt một viên gặp tai nạn với xác suất $\frac16$. Ta giả định các viên đường đều cân đối, dù do Oliver cưa, và không ảnh hưởng đến nhau. Vậy trung bình sau mỗi lượt còn lại năm phần sáu.

| Lượt | 0 | 1 | 2 | 3 | 4 | 8 | 12 |
|---|---:|---:|---:|---:|---:|---:|---:|
| $60\cdot(\frac56)^k$, mức trung bình | 60 | 50 | 41,7 | 34,7 | 28,9 | 14,0 | 6,7 |
| Một buổi tối | 60 | 48 | 41 | 34 | 29 | 15 | 6 |

(Ở trang này, máy tính đã tung đường, số khởi đầu là 42. Buổi tối của bạn sẽ có những con số khác.)

![Hình 1. Chiếc khay sau 0, 4 và 8 lượt. Chỗ trống là chỗ của viên đường đã gặp tai nạn.](figs/01-vi.svg)

Tối ấy, trong $60$ viên có $29$ viên sống qua bốn lượt đầu, tức $0{,}48$. Trong $29$ viên già ấy có $15$ viên sống qua bốn lượt nữa, tức $0{,}52$. Cả hai lần, con số chờ đợi đều là $\left(\frac56\right)^4\approx0{,}48$. Viên đường đã qua bốn lượt vẫn là một viên đường có dấu chữ thập ở một mặt, y như lúc đầu.

Số lượt là số nguyên, nên đây là phân phối hình học của Chương 5. Nếu xem mỗi lúc một dày hơn, mỗi lần với xác suất nhỏ hơn, ta sẽ đến phân phối của ngọn đèn, như trong Chuyện 6.2.

### Hai tờ tính tiền

Vậy có phải cứ để đèn cháy, không bao giờ nên thay trước khi đèn tắt? Chưa chắc. Một tai nạn giữa sương mù có thể rất tốn kém, và biết đâu cẩn thận lại hơn. Ta hãy đặt giá cho từng thứ. Giá này do chúng tôi nghĩ ra, bạn lấy giá khác cũng được.

- Một ngọn đèn mới giá $1$ xu, một cây nến mới cũng $1$ xu.
- Nếu đèn hay nến tự tắt, phòng tối om, có người khách vấp phải giá cắm ô, và tốn thêm $4$ xu.
- Trong cả hai trường hợp, người ta thắp ngay cái mới.

Đèn trên cửa trung bình cháy $10$ tháng và quên tuổi của mình. Nến cháy hết vào một lúc nào đó từ $8$ đến $12$ giờ sau khi thắp, lúc nào cũng như lúc nào, nên trung bình cháy $10$ giờ. Hai trung bình là cùng một con số, và chúng không giúp ta chọn được gì.

Một quy tắc là một cái tuổi. Đèn hay nến đến tuổi ấy thì thay, dù vẫn còn cháy. *Hãy tìm tuổi thay sao cho 100 giờ nến, hay 100 tháng đèn, tốn ít xu nhất.* Đoán cả hai tuổi rồi viết ra giấy. Nếu bạn đọc trên màn hình, hãy đặt tuổi rồi bấm nút. Nếu bạn đọc trên giấy, mấy dòng dưới hình sẽ chỉ cách tính tiền.

::: {.play #early-change}
![Hình 2. Những cây nến nối nhau trong 100 giờ, cây nào cháy đến 10 giờ thì được thay. Cây cuối chỉ bị mép hình cắt ngang. Phía dưới là hai tờ tính tiền, mỗi tờ đã có điểm đầu tiên.](figs/02-vi.svg)

Trên giấy: lấy $1000$ cây nến và tuổi thay là $10$ giờ. Mua cả $1000$ cây hết $1000$ xu. Một nửa tắt trước đó, trong khoảng từ $8$ đến $10$ giờ, tốn thêm $4\cdot500=2000$ xu. Nửa này trung bình sáng $9$ giờ, nửa kia sáng $10$ giờ, cộng lại là $9500$ giờ. Vậy $100$ giờ tốn $\frac{3000}{95}\approx31{,}6$ xu. Hãy làm như thế với các tuổi $4$, $8$ và $12$. Với $1000$ ngọn đèn, đếm thời gian sáng còn dễ hơn: Chuyện 6.2 cho biết cứ mỗi tai nạn ứng với $10$ tháng sáng. Thay sớm thì điều này vẫn đúng, vì tháng sáng nào cũng nguy hiểm như nhau, dù đèn bao nhiêu tuổi. Trước tuổi $10$ tháng có $632$ ngọn đèn tắt. Vậy có $632\cdot10=6320$ tháng sáng, tốn $1000+4\cdot632=3528$ xu, và $100$ tháng tốn $55{,}8$ xu. Hãy làm như thế với $3$, $20$ và $30$ tháng nhờ bảng trong Chuyện 6.2, và với ngọn đèn không bao giờ bị thay sớm. Chấm các điểm lên hai tờ tính tiền.
:::

### Thí nghiệm thứ hai: bàn tay muốn vẽ 10 xentimét

Bạn cần bút chì, giấy và một cây thước. Thước cứ nằm trong ngăn kéo cho đến cuối. Hãy vẽ bằng mắt một đường dài $10$ xentimét. Che đường ấy đi, vẽ đường tiếp theo, cứ thế cho đủ $30$ đường. Bây giờ mới lấy thước ra, đo từng đường đến milimét gần nhất, rồi tính trung bình và độ lệch chuẩn.

Đoán trước đã: trung bình có phải là $100$ milimét không? Và bao nhiêu đường của bạn cách trung bình không quá một độ lệch chuẩn?

Alice đã làm. (Ở đây cũng là máy tính cho cô mượn tay, số khởi đầu là 9.) Đường ngắn nhất của cô dài $82$ milimét, đường dài nhất $105$. Trung bình là $95$, độ lệch chuẩn là $5{,}5$.

| Khoảng cách đến trung bình | Ngọn đồi chờ đợi, trong 30 đường | Các đường của Alice |
|---|---:|---:|
| không quá 1 độ lệch chuẩn | 20,5 | 20 |
| không quá 2 độ lệch chuẩn | 28,6 | 29 |

![Hình 3. Ba mươi đường của Alice chia thành từng nhóm rộng 5 milimét, và ngọn đồi với trung bình 95, độ lệch chuẩn 5,5. Đường nét đứt là điều cô muốn.](figs/03-vi.svg)

Mới có ba mươi đường mà đồi khớp được thế là khá, dù từ $85$ đến $90$ đồi chỉ chờ chừng $4$ đường mà lại có $7$. Nhưng đồi không đứng ở số $100$. Vậy bàn tay cô có hai loại sai số. Một loại là độ phân tán, mỗi đường một khác. Loại kia là một thói quen: trung bình cô vẽ ngắn mất $5$ milimét. Nếu đem bình phương cả $30$ sai số như ông thanh tra vẫn làm thì trung bình của các bình phương là $55{,}5$. Trong đó $5^2=25$ thuộc về thói quen, còn $30{,}5$ thuộc về độ phân tán, và đó chính là phương sai. Muốn chữa thói quen, cô chỉ cần nhắm vào số $105$. Cách ấy không chữa được độ phân tán.

### Thí nghiệm thứ ba: cây bút chì không chịu yên

Bạn cần giấy kẻ ô và một cây bút chì dễ quay. Quay bút trên tờ giấy. Khi bút nằm yên, hướng của bút cho ta một đường thẳng. Đi sang phải một xentimét thì đường ấy lên cao bao nhiêu? Đó là độ dốc, và nếu đường đi xuống thì độ dốc là số âm. Với một đường gần như dựng đứng, hãy lấy một mẩu ngắn: lên $10$ xentimét mà chỉ sang phải $0{,}5$ thì độ dốc là $20$. Đây là cột cuối trong sổ của ông thanh tra, vì ở đây hướng nào cũng như hướng nào.

Quay $20$ lần. Sau $5$, $10$, $15$ và $20$ lần, hãy ghi trung bình của các độ dốc cho đến lúc ấy, và ghi cả trung vị: xếp các số theo thứ tự rồi lấy số đứng giữa, hoặc điểm chính giữa hai số đứng giữa.

| Số lần đã quay | 5 | 10 | 15 | 20 |
|---|---:|---:|---:|---:|
| Trung bình của độ dốc | 1,14 | 0,71 | 0,39 | 3,42 |
| Trung vị | 1,7 | 0,45 | 0,3 | 0,3 |

(Máy tính, số khởi đầu là 2.) Suốt mười lăm lần, trung bình có vẻ như muốn nằm nghỉ ở gần số $0$. Đến lần thứ mười sáu, bút chỉ gần như thẳng lên phía trên tờ giấy, với độ dốc $57{,}3$.

![Hình 4. Trung bình và trung vị sau từng lần trong 20 lần quay. Lần thứ mười sáu xô một đường đi xa, còn đường kia gần như không suy suyển.](figs/04-vi.svg)

Bây giờ là một cuộc cá. Bạn chọn số giọt trà: $1$, $10$, $100$ hoặc $1000$. Ngần ấy giọt rơi xuống bông hoa của Chuyện 6.5, rồi người ta tính trung bình của các độ dốc. Bạn thắng nếu trung bình ấy nằm giữa $-1$ và $1$. *Chọn số nào thì thắng được ít nhất 90 ván trong 100?* Bên cạnh là một cuộc cá y như thế với sai số dọc, vốn theo ngọn đồi. Hãy đoán cho cả hai.

::: {.play #steep-average}
![Hình 5. Hai cuộc cá đặt cạnh nhau. Tám cột sẽ cao bao nhiêu?](figs/05-vi.svg)

Trên giấy: lấy $20$ lần quay của bạn. Bao nhiêu trong $20$ số nằm giữa $-1$ và $1$? Bây giờ ghép chúng thành từng cặp, số thứ nhất với số thứ hai, số thứ ba với số thứ tư, cứ thế tiếp tục. Tính trung bình của mỗi cặp. Bao nhiêu trong $10$ trung bình nằm giữa $-1$ và $1$? Lấy hai số có hơn gì lấy một số không?
:::

## Câu đố

1. Nồi súp chín vào một lúc nào đó từ sáu giờ đến sáu rưỡi, lúc nào cũng như lúc nào. Sáu giờ mười, súp chưa chín. Xác suất để súp chín trước sáu giờ mười lăm là bao nhiêu? Và nếu tính thời gian bằng giờ thì mật độ lúc sáu giờ là bao nhiêu, lúc sáu giờ mười là bao nhiêu?
2. Trong quán này, bình trà chỉ vỡ vì tai nạn, và bình cũ cũng tốt như bình mới. Trong $1000$ bình, sau một năm còn $800$ bình lành. Sau hai năm còn bao nhiêu, và sau nửa năm còn bao nhiêu? Đến năm thứ mấy thì số bình lành chỉ còn một nửa?
3. Bánh sữa định làm mỗi chiếc $80$ gam. Khối lượng bánh theo ngọn đồi có kỳ vọng $80$ và độ lệch chuẩn $5$. Trong $1000$ chiếc có bao nhiêu chiếc nặng từ $75$ đến $90$ gam?
4. Ông thợ bánh mì chỉ mở cửa khi người khách thứ ba đứng trước cửa hàng. Khách đến tình cờ, từng người một, trung bình $4$ phút một người. Trung bình ông phải đợi bao lâu, độ lệch chuẩn là bao nhiêu? Xác suất để sau $8$ phút cửa hàng vẫn đóng là bao nhiêu?
5. Ngày phiên chợ, quán trà mở từ tám giờ sáng đến bốn giờ chiều. Lần này có năm người khách, ai cũng đến vào một lúc bất kỳ, lúc nào cũng như lúc nào, và không biết gì về nhau. Trung bình người cuối cùng đến lúc mấy giờ? Xác suất để cả năm người đều đến trước mười hai giờ trưa là bao nhiêu?
6. Năm tách trà có sai số $+1$; $-2$; $0$; $+1$ và $0$, tính bằng bước. Sai số trung bình là bao nhiêu, và tiền phạt là mấy xu? Với bàn tay của bà chủ quán, khoản phạt ấy có gì lạ không?
7. Ông thanh tra muốn cứu cột cuối trong sổ. Ông chỉ ghi độ lớn của mỗi độ dốc, bỏ dấu đi, và gạch hết những độ lớn trên $100$. Bây giờ trung bình chịu yên, ở gần số $3$. Người đồng nghiệp của ông chỉ gạch những độ lớn trên $1000$, và trung bình của ông ấy yên ở gần $4{,}4$. Hai ông đã đo được cái gì?
8. Máy tính cho các số $U=0{,}0668$; $0{,}5$ và $0{,}9332$. Từ mỗi số, hãy làm ra một thời điểm ấm nước reo, một ngọn đèn có kỳ vọng $10$ tháng, và một tách trà. (Với tách trà, hãy dùng bảng trong Chuyện 6.3.)
9. Bạn sẽ thử phân phối nào của chương này trước tiên, và điều gì phải đúng thì phân phối ấy mới hợp? (a) Vị trí của kim giây khi bạn tình cờ nhìn đồng hồ. (b) Thời gian đến ngôi sao băng tiếp theo. (c) Thời gian đến ngôi sao băng thứ mười. (d) Sai số của một nhiệt kế tốt. (e) Phần của một ngày có nắng. (f) Độ lớn của những viên sỏi bị đập vỡ hết lần này đến lần khác.

::: {.answers}
**Lời giải.**

1. Sau sáu giờ mười, thời điểm súp chín phân phối đều trên $20$ phút còn lại, nên xác suất là $\frac5{20}=\frac14$. Lúc sáu giờ, lát bánh dài nửa giờ và bơ dày $2$. Lúc sáu giờ mười còn một phần ba giờ, và bơ dày $3$.
2. Sau hai năm còn $1000\cdot0{,}8^2=640$ bình, sau nửa năm còn $1000\cdot\sqrt{0{,}8}\approx894$. Sau ba năm còn $512$, sau bốn năm chừng $410$. Vậy số bình xuống qua mức một nửa trong năm thứ tư.
3. Khối lượng nằm từ $1$ bước bên trái kỳ vọng đến $2$ bước bên phải. Diện tích bên trái $2$ là $0{,}9772$, bên trái $-1$ là $1-0{,}8413=0{,}1587$. Hiệu là $0{,}8185$, chừng $820$ chiếc trong $1000$.
4. Thời gian đợi có phân phối $\mathrm{Gamma}(3;\ \frac14)$. Kỳ vọng là $3\cdot4=12$ phút, phương sai là $3\cdot16=48$, nên độ lệch chuẩn chừng $6{,}9$. Trong $8$ phút trung bình có hai người khách đến. Cửa hàng còn đóng nếu mới có nhiều nhất hai người: $e^{-2}\,(1+2+2)\approx0{,}68$.
5. Người cuối trong năm người có phân phối $\mathrm{Beta}(5;\ 1)$ với kỳ vọng $\frac56$. Năm phần sáu của tám giờ là $6$ giờ $40$ phút, vậy trung bình người ấy đến lúc hai giờ bốn mươi chiều. Cả năm người đến trước mười hai giờ trưa với xác suất $\left(\frac12\right)^5=\frac1{32}$.
6. Sai số trung bình là số $0$, còn tiền phạt là $1+4+0+1+0=6$ xu. Tiền phạt của năm tách có phân phối $\chi^2(5)$ với kỳ vọng $5$, phương sai $10$ và độ lệch chuẩn $3{,}2$. Vậy $6$ xu chẳng có gì lạ.
7. Hai ông đã đo chỗ mình đặt vạch gạch bỏ. Mỗi lần nới vạch ra gấp mười, mỗi bên cân lại thêm một sức nặng gần như cũ, chừng $0{,}73$, và khi bỏ dấu thì cả hai bên cộng lại thêm chừng $1{,}5$. Giữ lại càng nhiều thì trung bình càng lớn, không có điểm dừng.
8. Ấm reo sau tám giờ $60\,U$ phút: 8 giờ 04, 8 giờ 30 và 8 giờ 56. Đèn cháy $-10\ln(1-U)$ tháng, tức $0{,}7$; $6{,}9$ và $27{,}1$ tháng. Các diện tích ấy ứng với $-1{,}5$; $0$ và $1{,}5$ bước, nên các tách chứa $188$, $200$ và $212$ mililít.
9. (a) Phân phối đều từ $0$ đến $60$, nếu việc bạn nhìn lên không dính dáng gì đến đồng hồ. (b) Phân phối mũ, nếu sao băng đến độc lập với nhau và lúc nào cũng với cùng một tốc độ. (c) Phân phối gamma với $r=10$, cũng với những điều kiện ấy. (d) Phân phối chuẩn, nếu sai số là tổng của nhiều nguyên nhân nhỏ và nhiệt kế không có thói quen nào. (e) Phân phối beta, vì đó là một tỉ lệ. Hai con số bên trong là gì thì phải có danh sách mới biết. (f) Phân phối loga-chuẩn, nếu có nhiều nhát đập độc lập và mỗi nhát để lại một phần ngẫu nhiên. Cả sáu trường hợp đều phải nhìn danh sách rồi mới tin.

*Hai tờ tính tiền.* Với nến, $100$ giờ tốn $25$ xu nếu thay lúc nến cháy được $4$ giờ, $12{,}5$ xu nếu thay ở tuổi $8$, $31{,}6$ xu ở tuổi $10$, và $50$ xu nếu để nến cháy hết. Với giá này, $8$ giờ là tuổi tốt nhất: thay trước đó là bỏ phí ánh sáng, thay sau đó thì bắt đầu có tai nạn. Với đèn, $100$ tháng tốn $78{,}6$ xu nếu thay ở tuổi $3$ tháng, $55{,}8$ xu ở tuổi $10$, $51{,}6$ xu ở tuổi $20$, $50{,}5$ xu ở tuổi $30$, và $50$ xu nếu không bao giờ thay sớm. Trong $100$ tháng sáng, trung bình có $10$ tai nạn, theo quy tắc nào cũng vậy, và chúng tốn $40$ xu. Thay sớm không tránh được tai nạn nào, chỉ làm cho phải mua thêm đèn.

*Cuộc cá về trung bình.* Với sai số dọc, một giọt thì thắng chừng $68$ ván trong $100$, mười giọt thì hơn $99$ ván, một trăm giọt thì hầu như ván nào cũng thắng. Với độ dốc thì $1$, $10$, $100$ hay $1000$ giọt cũng chỉ thắng chừng $50$ ván trong $100$, vì trung bình có phân phối y hệt như một độ dốc. Trong $20$ lần quay của chúng tôi, có $12$ số và $5$ trong $10$ cặp nằm giữa $-1$ và $1$.
:::

## Sổ tay của cả chương

Gần bốn giờ sáng, Alice kẻ một cái bảng cho cả chương. Cô dành một cột cho những gì mỗi phân phối nhớ, một cột cho những gì mỗi phân phối quên, còn Oliver thì gọt bút chì.

| Phân phối | Mô tả cái gì | Nhớ gì | Quên gì | Cẩn thận |
|---|---|---|---|---|
| Đều | Một thời điểm giữa hai đầu cố định | Điểm cuối: mỗi phút im lặng đưa tiếng cồng đến gần hơn | Điểm đầu: những lúc còn lại đều như nhau | Bình phương lên thì không còn đều |
| Mũ | Thời gian chờ một tai nạn | Không nhớ gì | Tuổi của mình | $\lambda$ là tốc độ, còn kỳ vọng là $\frac1\lambda$ |
| Chuẩn | Sai số quanh một điều đã nhắm | Chỗ nhắm $\mu$ và độ phân tán $\sigma$ | Mọi chuyện khác về bàn tay | Nhìn danh sách trước, có khi là hai ngọn đồi |
| Gamma | Thời gian đợi người khách thứ $r$ | Bao nhiêu ghế đã có người | Những người ấy đến lúc nào | Cộng phương sai, đừng cộng độ lệch chuẩn |
| Beta | Vị trí theo thứ tự, và tỉ lệ | Bao nhiêu người đến trước và đến sau | Đó là những ai | Hai con số cho ra rất nhiều dáng |
| Chi bình phương | Tổng của $k$ bình phương sai số | Chỉ tổng các bình phương | Từng sai số, và dấu của sai số | Các sai số phải độc lập |
| Cauchy | Một sai số chia cho một sai số khác | Hướng của giọt trà | Khoảng cách | Không có kỳ vọng, nhưng có trung vị |
| Loga-chuẩn | Kích cỡ sinh ra do phép nhân | Chỉ tích của mọi nhát búa | Từng nhát búa, và thứ tự của chúng | Kỳ vọng lớn hơn trung vị |

Dưới bảng, cô ghi con đường đi từ một phân phối đến mọi phân phối khác. Lấy một số $U$ phân phối đều, đi ngang sang đường cong $F$, rồi đi xuống $T=F^{-1}(U)$. Những con số làm ra như thế đều theo đường cong ấy.

::: {.verse}
**Bốn giờ sáng**

| Ấm nghe ngóng tiếng cồng xa,
| Phút nào im lặng cũng là bớt đi.
| Đèn treo chẳng nhớ điều gì,
| Đêm nay cháy tiếp khác chi đêm đầu.
| Ghế ghi số khách trước sau,
| Đồi ghi hai số, một câu đủ lời.
| Trước khi thay sớm, bạn ơi,
| Hỏi xem thêm tuổi, phần đời bớt không?
:::

Cây nến bên cửa sổ được thắp lúc chín giờ tối. Năm giờ sáng, bà chủ quán trở dậy, thổi tắt nến và thắp cây mới, dù cây cũ còn cháy rất tốt. Ngọn đèn trên cửa thì bà không đụng đến.

Ông thanh tra đã thức. Ông đọc hai tờ tính tiền, đọc lại lần nữa, rồi ngồi một lúc trên ghế dài không nói gì. Mãi sau ông mới bảo, dưới văn phòng của ông có cả một hầm đầy những ngọn đèn được thay kịp thời.

## Cánh cửa tiếp theo

Khi các cửa đã mở, Alice và Oliver đi bộ về nhà dọc bờ sông. Trên những mái nhà, chỗ sương mỏng, có một con diều đứng lẻ loi. Không thấy ai đang giữ dây.

"Diều bay cao bao nhiêu nhỉ?" Oliver hỏi, và câu này thì dễ, vì với một độ cao thì đã có đủ đường cong để chọn. Nhưng sợi dây căng và đang ngân lên. Vậy còn một con số thứ hai: gió kéo mạnh đến đâu. Có thể ghi một nghìn độ cao vào một danh sách rồi tìm đường cong cho chúng, ghi một nghìn sức kéo vào danh sách khác rồi tìm đường cong cho sức kéo.

![Hình 6. Một con diều, một sợi dây và hai con số: độ cao và sức kéo.](figs/06-vi.svg)

Alice vẫn nhìn sợi dây. Hai con số cùng do một ngọn gió mà ra, cùng treo vào một con diều. Nếu có người bảo bạn rằng hôm nay diều bay rất cao, bạn có còn mù mờ về sức kéo như trước không? Muốn trả lời thì phải xét cả hai con số cùng một lúc, mà chương này chưa có đường cong nào cho việc ấy.
