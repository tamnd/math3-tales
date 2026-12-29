---
title: Đoán một lũy thừa
---

::: sofar
**Chuyện đã qua.** Ông Edmund đã hứa không bao giờ lát hai lần cùng một kiểu, và ông thư ký tòa thị chính muốn biết lối đi 32 bước của hiệu giặt có bao nhiêu kiểu lát. Với viên ngắn và viên dài thì mỗi số là tổng của hai số đứng trước. Thế thì chỉ việc cộng. Nhưng tối Chủ nhật có một sà lan chở đá mới đến, và một nửa số viên dài màu đỏ.
:::

Oliver đã cộng cho đến giờ đi ngủ. Sáng thứ Hai cậu mang tờ giấy đến cửa hiệu, gấp thật nhỏ, và không cho ai xem. Cậu bỏ nó vào lò sưởi.

"Viên dài màu đỏ thì khác gì viên dài màu xám nhỉ?" ông Edmund hỏi. "Có mỗi cái màu."

Họ hỏi bà Lommisk. Thứ Hai là ngày giặt, cái giỏ của bà cao đến mức bà phải đi bằng đầu gối mới lọt qua cửa hiệu. Bà dừng trước hai lối đi và nhìn khoảng đất trước mặt mình. "Lối này của tôi," bà nói. "Còn lối kia có viên đỏ. Tôi không vào đâu." Rồi bà đi tiếp, vẫn bằng đầu gối.

"Vậy là khác," Oliver nói.

Alice đang đứng trên viên cuối của một lối đi. "Viên này có thể ngắn," cô nói. "Thế thì bên dưới còn một lối đi ngắn hơn một bước. Hoặc nó dài và màu xám, phần còn lại ngắn hơn hai bước. Hoặc nó dài và *màu đỏ*, phần còn lại cũng ngắn hơn hai bước." Cô chuyển chân từ viên này sang viên kia. "Vậy là số đứng trước, cộng hai lần số đứng trước nữa."

$$a_n = a_{n-1} + 2a_{n-2}$$

Lối đi không có bước nào thì có một kiểu, là kiểu không có đá. Một bước cũng có một kiểu. Từ đó trở đi Oliver vừa đi vừa đọc được: 1, 1, 3, 5, 11, 21, 43.

![Hình 1. Tất cả các lối đi dài bốn bước, xếp theo viên cuối. Có 5 lối kết thúc bằng viên ngắn, 3 lối bằng viên dài màu xám, 3 lối bằng viên dài màu đỏ. Cộng lại là 11.](figs/2-last.svg)

## Hai tờ giấy dài

Lần này ông thư ký tòa thị chính không liều. Ông dẫn theo hai người ngày nào cũng cộng vì họ thích cộng, là ông thư ký hàng và bà thư ký cột. Ông xếp họ ngồi hai bàn, quay lưng vào nhau. "Cộng đến ba mươi hai," ông nói. "Rồi mình so."

Suốt buổi sáng im phăng phắc. Chỉ nghe thấy hai cây bút và cái đồng hồ.

![Hình 2. Mười một giờ rưỡi. Ông thư ký hàng và bà thư ký cột đã cộng đến 32 bước, lưng quay vào nhau.](figs/2-clerks.svg)

Mười một giờ rưỡi, ông thư ký hàng đặt bút xuống, thật ngay ngắn. Một lát sau bà thư ký cột cũng đặt bút. Mỗi người có một tờ giấy dài với ba mươi ba con số. Ông thư ký tòa thị chính nhìn dòng cuối của tờ này, rồi nhìn dòng cuối của tờ kia.

| | 32 bước |
| --- | --- |
| ông thư ký hàng | 2.863.311.531 |
| bà thư ký cột | 2.875.108.101 |

"Có một người cộng sai," ông nói.

"Đúng vậy," ông thư ký hàng nói.

"Đúng vậy," bà thư ký cột nói.

Không ai quay lại.

"Sai ở dòng nào?" ông Edmund hỏi.

"Sai một dòng thì mọi dòng sau đều sai theo," Oliver nói. "Số nào cũng từ hai số đứng trước mà ra. Muốn kiểm số cuối thì phải làm lại từ đầu."

"Thì làm lại," ông thư ký hàng nói, tay lấy một tờ giấy mới.

"Thế nếu ra một số thứ ba?" ông thư ký tòa thị chính hỏi. Ông nhìn đồng hồ. Mười hai giờ ông ăn bánh mì. Ông không phải người hay nghi ngờ ai, nhưng ông phải ký, mà đã ký thì ông muốn biết mình ký cái gì. "Tôi cần một dòng thôi," ông nói. "Một dòng mà tự tôi tính được. Tôi không muốn phải tin ba mươi dòng khác trước đã."

## Gần như gấp đôi

Oliver nằm dài ra sàn cửa hiệu với mấy con số đầu tiên. Nằm thẳng thì cậu nghĩ tốt hơn.

$$1,\ \ 1,\ \ 3,\ \ 5,\ \ 11,\ \ 21,\ \ 43,\ \ 85$$

"Chúng gần như gấp đôi," một lúc sau cậu nói. "Hai lần 5 là 10, mà đây là 11. Hai lần 11 là 22, mà đây là 21. Lần nào cũng lệch một."

"Thì cứ cho nó gấp đôi đi," ông Edmund nói. "Bạn bè với nhau, một viên đá có đáng gì."

"Lần nào cũng lệch một," ông thư ký tòa thị chính nói. "Tôi không ký vào chữ *gần như* được."

Oliver viết ra dãy số gấp đôi thật: 1, 2, 4, 8, 16, 32. Rồi cậu làm một việc mà về sau cậu không giải thích được. Cậu hỏi xem chúng có biết quy tắc không. "4 là 2 cộng hai lần 1," cậu đọc. "8 là 4 cộng hai lần 2. 16 là 8 cộng hai lần 4." Cậu ngồi bật dậy. "Chúng *biết* đấy! Dãy gấp đôi theo đúng quy tắc của đá. Đúng không lệch chút nào."

"Thế sao nó lại sai?" Alice hỏi.

"Nó có sai đâu. Nó chỉ bắt đầu sai thôi. Một bước thì nó bảo có hai lối, mà thật ra có một." Cậu lại nằm xuống. "Tiếc thật. Dãy này dễ thế. Số thứ ba mươi hai nói được luôn, chẳng cần những số kia. Cứ hai nhân hai nhân hai, ba mươi hai số hai là xong."

Alice nhìn chữ *hai* một lúc.

"Mà sao lại là hai?" cô hỏi. "Sao không phải mỗi lần gấp ba? Hay một số nào khác?"

Họ thử. Đặt một số, rồi số ấy nhân với chính nó, xem quy tắc có đúng không. Với ba thì được 1, 3, 9. Nhưng quy tắc đòi 3 cộng hai lần 1, tức là 5. Với một thì được 1, 1, 1. Nhưng quy tắc đòi 3.

Bạn dừng ở đây một chút và tự tìm xem. Lấy số 1, rồi một số nào đó, rồi số ấy nhân với chính nó. Số cuối phải bằng số ở giữa cộng thêm hai. Số hai làm được. Còn ai làm được nữa?

"Mười thì to quá," ông Edmund nói. Ông đã bắt đầu thấy thích.

"Thế ở phía bên kia có gì ạ?" Alice hỏi.

"Bên kia của cái gì?"

"Của số không ạ." Cô cầm lấy viên phấn. "Âm một. Mỗi lần nhân với âm một. Thế thì được 1, âm 1, 1, âm 1." Cô chỉ tay vào từng số. "Âm 1 cộng hai lần 1 là 1. Đúng rồi! Còn 1 cộng hai lần âm 1 là âm 1. Lại đúng. Cứ thế đúng mãi!"

"Tôi không có bán đá âm," ông Edmund nói.

"Bác có phải lát chúng đâu," Alice nói. "Bác chỉ phải cộng chúng thôi ạ."

## Hai dãy số trên một tờ giấy

Vậy là có hai dãy theo đúng quy tắc, một dãy lớn dần và một dãy chỉ nhảy qua nhảy lại. Chẳng dãy nào bắt đầu bằng 1 và 1.

"Khi tôi cộng hai hàng của tôi," ông thư ký hàng bỗng nói, "thì tổng cũng là một hàng." Ông vẫn không quay lại. Nhưng nãy giờ ông có nghe.

"Mà nếu cả hai cùng theo một quy tắc như của các cháu," bà thư ký cột nói, "thì tổng cũng theo quy tắc ấy. Cộng trước rồi dùng quy tắc, hay dùng quy tắc trước rồi cộng, đằng nào cũng thế." Bà im một lúc. "Cột thì cũng vậy."

Oliver đã viết từ nãy. Cậu không lấy mỗi dãy một lần, vì như thế sẽ bắt đầu bằng 2 và 1. Cậu thử vài lần ở mép giấy. Rồi cậu lấy dãy gấp đôi hai lần và dãy nhảy một lần.

| số bước | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| hai lần dãy gấp đôi | 2 | 4 | 8 | 16 | 32 | 64 | 128 |
| dãy nhảy | 1 | −1 | 1 | −1 | 1 | −1 | 1 |
| cộng lại | 3 | 3 | 9 | 15 | 33 | 63 | 129 |

"3 và 3," Alice nói. "Mình cần 1 và 1 cơ."

"Lớn gấp ba," Oliver nói. "Nhưng *cả hai* chỗ đều lớn gấp ba. Vậy thì chỗ nào cũng lớn gấp ba." Cậu chia. "1, 1, 3, 5, 11, 21, 43."

Không ai nói gì. Người ta nghe thấy hai người thư ký đặt bút xuống lần thứ hai trong buổi sáng.

![Hình 3. Đường trơn là hai phần ba của dãy gấp đôi. Các số đếm thật nhảy qua nhảy lại hai bên đường ấy, lần nào cũng lệch một phần ba kiểu.](figs/2-hop.svg)

"Không thể ra số khác được," Oliver chậm rãi nói. "Nó theo quy tắc, và hai số đầu thì đúng. Mà hai số đầu đã đúng thì quy tắc làm ra mọi số còn lại. Nó có được chọn đâu."

Cậu chép lại vào một tờ giấy sạch cho ông thư ký tòa thị chính, vừa đúng một dòng.

$$a_n = \frac{2^{n+1} + (-1)^n}{3}$$

Ông thư ký tòa thị chính mang tờ giấy ra cửa sổ. Với 32 bước thì ông cần tích của ba mươi ba số hai. Ông tính theo cách của ông: mười lần gấp đôi là 1.024, nên ba chục lần gấp đôi là 1.024 nhân 1.024 nhân 1.024, rồi còn ba lần nữa. Ông tính mất mười lăm phút, vừa tính vừa ngân nga.

$$\begin{aligned}
1.024 \cdot 1.024 \cdot 1.024 \cdot 8 &= 8.589.934.592 \\
8.589.934.592 + 1 &= 8.589.934.593 \\
8.589.934.593 : 3 &= 2.863.311.531
\end{aligned}$$

"Ông thư ký hàng đúng," ông nói.

Ông thư ký hàng chỉnh lại cây bút cho thẳng, dù nó đang thẳng. Bà thư ký cột cầm tờ giấy của mình lên, không nói nửa lời. Bà không dò từ trên xuống. Bà thử công thức của Oliver ở dòng 24, thì dòng của bà sai. Bà thử dòng 12, thì dòng của bà đúng. Thử thêm ba lần nữa là bà tìm ra. "Mười sáu bước," bà nói. "Đáng lẽ là 43.691. Tôi viết 43.961." Bà nhìn hai con số với vẻ gần như nể phục. "Chúng có cùng những chữ số ấy. Dò lại bao nhiêu lần tôi cũng sẽ đi qua mất."

"Cô kiểm được một dòng mà không cần những dòng kia," giáo sư Abel nói. Nãy giờ ông ngồi trên cầu thang với một tách trà và để mọi người làm. "Khác nhau ở chỗ ấy. Quy tắc cho biết cách đi một bước. Công thức cho biết mình đang ở đâu."

"Thế mình tìm ra nó bằng cách nào ạ?" Alice hỏi. "Bọn cháu chỉ đoán thôi mà."

"Các cháu đoán một lũy thừa," giáo sư nói. "Nhưng rồi các cháu đem thử, và thử xong thì nó không còn là đoán nữa."

Ông thư ký hàng và bà thư ký cột đã quay ghế lại với nhau. Hai người cùng làm một bài thơ, ông lo các dòng, bà lo các vần, còn ông thư ký tòa thị chính đóng dấu lên trên.

::: verse
| Đoán đi, một lũy thừa thôi,
| thử vào quy tắc, khớp rồi thì ghi.
| Khớp thêm số nữa cũng ghi,
| trộn hai dãy lại vẫn y luật này.
| Hai số đầu đã đúng ngay
| thì bao nhiêu số sau này đúng theo.

*Bài này treo trong phòng của hai người thư ký, bên trên cái bàn cất những tờ giấy cộng sai. Người ta không vứt chúng đi. Biết đâu có người cần.*
:::

## Bí mật toán học

Một quy tắc như $a_n = a_{n-1} + 2a_{n-2}$ gọi là **hệ thức truy hồi tuyến tính** cấp hai: mỗi số là tổng của hai số đứng trước, mỗi số nhân với một hệ số không đổi. Ta thử $a_n = r^n$ với $r$ khác không. Quy tắc nói $r^n = r^{n-1} + 2r^{n-2}$. Chia cho $r^{n-2}$ thì chỉ còn một phương trình ngắn, và với $n$ nào nó cũng là phương trình ấy:

$$r^2 = r + 2, \qquad \text{hay} \qquad (r-2)(r+1) = 0.$$

Vậy $2^n$ và $(-1)^n$ theo đúng quy tắc, và không có lũy thừa nào khác. Đa thức $x^2 - x - 2$ gọi là **đa thức đặc trưng** của quy tắc.

Nếu hai dãy theo đúng quy tắc thì mọi cách trộn $b_1 2^n + b_2 (-1)^n$ cũng thế, vì ta được phép cộng hai quy tắc lại. Bây giờ chọn cách trộn sao cho chỗ bắt đầu đúng. Với $n = 0$ và $n = 1$ phải ra 1 và 1:

$$b_1 + b_2 = 1, \qquad 2b_1 - b_2 = 1.$$

Từ đó $b_1 = \frac{2}{3}$ và $b_2 = \frac{1}{3}$. Một dãy theo quy tắc này được định sẵn bởi hai số đầu, nên cách trộn ấy *chính là* dãy số kiểu lát. Cách này dùng được cho mọi quy tắc cùng loại nếu phương trình có hai nghiệm khác nhau. Nếu bước cuối phải ngoái lại $k$ số thì cần $k$ nghiệm khác nhau và $k$ số đầu.

::: {.play #two-lines}
![](figs/play-still.svg)

**Trộn hai lũy thừa.** Mỏ đá gửi đến đá nhiều màu hơn. Trước hết hãy tìm hai số có lũy thừa theo đúng quy tắc. Rồi trộn hai dãy, dãy này mấy phần, dãy kia mấy phần, cho đến khi chỗ bắt đầu đúng. Hãy để ý xem cách trộn đúng có liên quan gì đến hai số kia. *Trên giấy: viên ngắn có một màu, viên dài có sáu màu. Hai lũy thừa nào theo đúng quy tắc? Có bao nhiêu lối đi dài bốn bước?*
:::

## Câu đố

1. Mỏ đá gửi viên ngắn hai màu và viên dài ba màu. Khi ấy $a_n = 2a_{n-1} + 3a_{n-2}$, với $a_0 = 1$ và $a_1 = 2$. Hãy tìm công thức. Có bao nhiêu lối đi dài sáu bước?
2. Ông thư ký tòa thị chính muốn kiểm một con số trong truyện này mà không có thời gian. Ông chỉ xem nó có lẻ không. Với dãy 1, 1, 3, 5, 11, 21 thì cách kiểm ấy có tốt không? Nó có tìm ra lỗi của bà thư ký cột không?
3. Một dãy bắt đầu bằng 0 và 1, và mỗi số là số đứng trước *trừ đi* số đứng trước nữa. Hãy viết tám số đầu. Lũy thừa của số nào theo đúng quy tắc này?

::: answers
**1.** $r^2 = 2r + 3$ có nghiệm 3 và −1, và $a_n = \frac{1}{4}(3^{n+1} + (-1)^n)$. Với sáu bước thì được $(2187 + 1) : 4 = 547$. **2.** Số nào trong dãy cũng lẻ, vì nó là một số lẻ cộng với hai lần một số khác. Vậy gặp số chẵn thì chắc chắn sai. Nhưng 43.961 là số lẻ, và mọi số sau nó cũng lẻ, nên cách kiểm ấy chẳng tìm ra gì. **3.** 0, 1, 1, 0, −1, −1, 0, 1. Cứ sáu số thì lặp lại. Không số nào trên trục số theo được, vì $r^2 = r - 1$ không có nghiệm thực. Nó có hai nghiệm phức, và với hai nghiệm ấy thì mọi điều trong truyện vẫn đúng như cũ, dù các số trong dãy vẫn là số nguyên.
:::

## Chỗ câu chuyện nói chưa thật

Hai người cộng suốt một buổi sáng thì không chỉ sai một chỗ. Người viết biết điều này, vì người viết đã thử.

Phương trình $r^2 = r + 2$ rất dễ tính. Nghiệm của nó là hai số nguyên, và một cô bé có viên phấn là tìm được. Phần lớn các quy tắc khác thì khó chiều hơn. Đá của ông Edmund hôm thứ Bảy, khi chưa có viên đỏ, dẫn đến $r^2 = r + 1$, và chẳng có số nguyên nào chịu. Bạn cứ thử mà xem. Một thì bé quá, hai thì lớn quá.

## Trên bến tàu

Oliver đã thử thật, ở cầu thang, tối thứ Hai. "Chắc nó nằm giữa một và hai," cậu nói.

"Giữa một và hai chẳng có gì cả," ông Edmund nói. "Có thì tôi đã biết. Tôi bán cả một lẫn hai mà."

Ông đang rất vui. Trên tờ khai của tòa thị chính đã có một con số, và nó dài mười chữ số. Nếu mỗi ngày ông lát một lối thì hơn bảy triệu năm mới hết. "Ông thị trưởng phải xem mới được," ông nói. "Không chỉ xem con số. Phải xem *lối đi*." Vì thế ông đã đặt làm một tấm bảng mẫu treo trong cửa sổ, có đủ mọi lối đi dài sáu bước, lối nọ dưới lối kia. Làm mẫu thì không cần đá thật. Đá con con là đủ, một bước bằng một đốt ngón tay, và đá như thế thì muốn dài bao nhiêu cũng có.

"Bao nhiêu cũng có ạ?" Oliver hỏi.

"Một, hai, ba, bốn, năm hay sáu," ông Edmund nói. "Tất cả ở dưới hầm. Mai cháu mang lên nhé? Chắc không nhiều đâu."

Oliver nhìn ông Edmund. Đúng cái giọng ấy, hôm thứ Bảy ông đã nói là ông đếm trên ngón tay cũng xong.

"Cháu muốn biết con số trước đã ạ," Oliver nói.

## Hai tấm thẻ trong ngăn kéo của giáo sư

*Điều gì viết trên thẻ đều có thật. Còn lại là truyện.*

::: card
**Người ấy là ai? · Ernst Jacobsthal, người định sang Anh**

Các số 1, 1, 3, 5, 11, 21, 43 mang tên Ernst Jacobsthal, sinh ở Berlin năm 1882. Vì là người Do Thái, năm 1934 ông bị tước quyền giảng dạy. Năm 1939 ông lên đường sang Anh với người anh trai, và dọc đường ông ghé Trondheim thăm bạn là Max Dehn. Chiến tranh nổ ra, thế là ông ở lại. Năm 1942 ông phải trốn đi, dù ông không biết trượt tuyết. "Dù có phải bò bằng bụng qua biên giới thì họ cũng phải đi", đó là lời nhắn của giáo sư Tambs Lyche, người đã ở lâu trong trại Falstad. Ông sang được Thụy Điển. Sau chiến tranh ông trở lại Trondheim và nhập quốc tịch Na Uy.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Ernst Jacobsthal", MacTutor History of Mathematics; dãy số: OEIS, A001045.*
:::

::: card
**Đang làm việc hôm nay · Món đồ chơi tự cộng ra giọng nói**

Tháng Sáu năm 1978, một món đồ chơi biết nói của hãng Texas Instruments ra cửa hàng. Chiếc Speak & Spell có bộ tổng hợp tiếng nói đầu tiên nằm gọn trong một con chip. Bên trong là một hệ thức truy hồi tuyến tính: mỗi mẩu âm thanh nhỏ được làm từ những mẩu ngay trước nó, nhân với các hệ số cố định rồi cộng lại, thêm một cú đẩy nhẹ. Trước ngày ra mắt, một người trong nhóm gọi điện cho các nhà khoa học mà nhóm đã học theo. John Markel hỏi tiền bản quyền của mình đâu. Người ta bảo sắp gửi đến. Một tuần sau ông nhận được một chiếc Speak & Spell.

*Nguồn: Robert M. Gray, "Linear Predictive Coding and the Internet Protocol", 2010, mục 20.*
:::

::: links
**Truyện sau:** 6.3, *Khi hai lần đoán trùng nhau*, khi Oliver chỉ chịu xuống hầm sau khi biết mình phải đi mấy lượt.

**Quay lại:** 6.1, *Viên cuối dài một hay dài hai*, nơi có bàn chân đặt trên viên cuối. Và A1 8.1, *Mũi tên không chịu đổi phương*, cho những thứ chỉ dài ra mà không đổi hướng.

**Bưu thiếp từ ga A1** (Đại số tuyến tính): *"Oliver thân mến, chúng tôi nghe nói cậu có hai dãy số cộng lại mà vẫn theo quy tắc cũ. Một nơi như thế thì chúng tôi có sẵn tên gọi, có một căn phòng, và trong phòng có hai cái ghế. Edmund & Sons, chi nhánh Không Gian."*

**Trong Math3 Handbook:** D1, mục 6.2, định lý `thm:distinct-roots-solution` và ví dụ `ex:rec-two-roots`. Quy tắc lặp lại sau sáu số là ví dụ `ex:rec-complex-roots`.
:::
