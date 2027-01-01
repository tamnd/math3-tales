---
title: Đâu cũng thấy dấu trừ
form: 2
quote: "Cộng lại ra âm mười ba, thế mà còn hỏi sao tôi kêu to."
by: "Chuông của cột 3, khi có người hỏi thăm"
---

Chuông thường kêu để báo có khách. Chuông trên tường phòng máng lăn bi thì kêu để than phiền. Trong sáu cái, hai cái đã kêu từ giữa trưa, mỗi cái một nhịp, và chẳng có cánh cửa nào để ra mở cho chúng chịu im.

Người khổ nhất là bác Corbren, người trông coi máng lăn bi. Mỗi lần thả một viên bi, bác bỏ mũ ra và lắng tai cho đến khi viên bi nằm yên dưới đáy, bấy giờ mới đội mũ lại. Từ trưa đến giờ bác chưa nghe thấy viên nào tới nơi. Thế là bác đứng đó từ trưa, mũ cầm trên tay, hai tai đã bắt đầu lạnh.

Dưới dãy chuông treo một tấm bảng có chín ô, xếp thành ba hàng ba cột. Mỗi ô là một tấm lật: mặt trước ghi một số, mặt sau ghi đúng số ấy nhưng đổi dấu. Sau lưng $3$ là $-3$, sau lưng $-6$ là $6$. Mỗi hàng và mỗi cột có một cái chuông và một cần gạt riêng. Chuông cộng ba số trong hàng hay cột của mình, thấy tổng âm thì kêu. Cần gạt lật cùng lúc cả ba tấm, nhưng khi chuông im thì cần bị khóa. Chỉ chuông nào đang kêu mới mở khóa cho cần của mình.

![Hình 1. Tấm bảng lúc giữa trưa. Hai chuông màu cam đang kêu: hàng 2 có tổng −1, cột 3 có tổng −13. Cần có núm màu cam là cần đang mở khóa.](figs/01-vi.svg)

Dù trên bảng ghi những số nào, có phải lúc nào ta cũng làm cho cả sáu chuông im được không? Hay có thể gạt vụng đến mức chúng kêu mãi mãi?

Khoan đọc tiếp, bạn hãy thử đã. Viết chín số ấy lên chín mảnh giấy, mặt sau ghi số đổi dấu. Thấy hàng nào hay cột nào có tổng âm thì lật cả hàng hay cả cột ấy.

## Oliver chạy

Oliver vớ ngay cái cần gần nhất đang mở khóa, cần của hàng 2. Ba tấm lật kêu lách cách. Chỗ cũ là $-1$, $6$, $-6$ thì nay là $1$, $-6$, $6$. Tổng của hàng trước là $-1$, giờ là $1$.

![Hình 2. Một lần gạt cần của hàng 2. Ba tấm lật qua mặt kia, và tổng của hàng cũng đổi dấu theo.](figs/02-vi.svg)

Chuông hàng 2 im bặt. Oliver vừa kịp đắc ý thì chuông cột 2 kêu lên. Cột này nãy giờ ngoan ngoãn lắm, tổng những $11$. Nhưng cột 2 có một ô nằm trên hàng 2, số $6$ ở đó vừa thành $-6$, mà $3-6+2$ là $-1$.

Cậu gạt cột 2, thì hàng 1 và hàng 3 cùng kêu. Cậu gạt hàng 1, rồi gạt hàng 3, thì đến lượt cột 1, cái chuông cả ngày chưa hé một lời. Sửa được hàng thì dễ làm hỏng cột, vì ô nào cũng thuộc về một hàng và một cột, chiều bên này có khi mất lòng bên kia.

![Hình 3. Tấm bảng lúc đầu và sau từng lần gạt của Oliver. Hàng hay cột có khung xanh là chỗ cậu sắp gạt, dấu màu cam là chuông đang kêu. Sau lần thứ năm, không còn chuông nào kêu.](figs/03-vi.svg)

Sau lần gạt thứ năm, cả phòng yên lặng. Bác Corbren giơ một ngón tay. Xa xa có tiếng bi chạm đáy, và bác đội mũ lên.

Nhưng như thế có phải là may không? Ngày mai bảng lại mang những số khác, mà sức một cậu bé thì có hạn. Oliver muốn biết chắc là sẽ xong ngay từ trước khi bắt tay vào gạt. Cậu đi tìm một thứ gì đó cứ mỗi lần gạt lại khá hơn. Thoạt tiên cậu đếm số chuông đang kêu, sau đó đếm số dấu trừ.

| Sau lần gạt | Cần | Số chuông kêu | Số dấu trừ |
|---|---|---:|---:|
| lúc đầu | | 2 | 4 |
| 1 | hàng 2 | 2 | 3 |
| 2 | cột 2 | 3 | 4 |
| 3 | hàng 1 | 1 | 3 |
| 4 | hàng 3 | 1 | 2 |
| 5 | cột 1 | 0 | 1 |

Lần gạt thứ hai làm hỏng cả hai cách đếm: chuông kêu nhiều hơn, dấu trừ cũng nhiều hơn. Vậy cả hai con số ấy đều chẳng hứa được điều gì. Một con số đã có lần xấu đi thì còn có thể xấu đi lần nữa, và biết đâu cứ thế quay vòng mãi.

::: {.verse}
**Người đi dỗ chuông**

| Dỗ xong hàng dưới vừa im,
| Cột bên đã réo như chim đòi mồi.
| Cột kia dỗ mãi mới thôi,
| Hai hàng hai phía tức thời kêu vang.
|
| "Mới vừa dỗ đấy, hỡi hàng!"
| "Vừa im lại hỏng, mời sang dỗ nhờ!"
| Chạy từ trưa đến bây giờ,
| Mồ hôi ướt áo, mệt phờ đôi chân.
:::

## Một con số cho cả tấm bảng

Alice thì đã thôi nhìn từng hàng từng cột. Hàng nào, cột nào cũng chỉ lo cho mình, có hỏi một cái chuông đang dỗi xem cả tấm bảng ra sao thì cũng bằng thừa. Cô bé muốn một con số chung cho cả chín ô, và cô làm cách giản dị nhất: cộng hết lại. Giữa trưa, **tổng của cả bảng** là $T=4$.

Một lần gạt làm gì với $T$? Có ba tấm lật, sáu tấm còn lại chẳng hay biết gì. Vậy tổng của hàng hay cột vừa gạt thay đổi bao nhiêu thì $T$ thay đổi bấy nhiêu. Mà về tổng ấy, ta biết hai điều. Trước khi gạt, tổng ấy âm, vì nếu không thì cần đã bị khóa. Sau khi gạt, tổng ấy đổi dấu, vì cả ba số đều đổi dấu. Một hàng có tổng $-3$ thành một hàng có tổng $3$, và $T$ tăng thêm $6$. Nói chung:

$$-s\ \longrightarrow\ s,\qquad T\ \longrightarrow\ T+2s\qquad(s>0)$$

![Hình 4. Lần gạt thứ tư, ở hàng 3. Sáu ô không bị lật vẫn có tổng 15. Trước khi gạt, hàng 3 bớt đi 3. Sau khi gạt, hàng 3 thêm vào 3. Vì thế tổng cả bảng đi từ 12 lên 18.](figs/04-vi.svg)

Gạt hàng hay gạt cột, cũng vậy. Ở chỗ khác có bao nhiêu chuông thức dậy, cũng vậy. Đây vẫn là năm lần gạt khi nãy, có thêm tổng cả bảng ở cột cuối.

| Lần gạt | Cần | Tổng của hàng (cột) lúc trước | và lúc sau | Tổng cả bảng $T$ |
|---|---|---:|---:|---:|
| lúc đầu | | | | 4 |
| 1 | hàng 2 | −1 | 1 | 6 |
| 2 | cột 2 | −1 | 1 | 8 |
| 3 | hàng 1 | −2 | 2 | 12 |
| 4 | hàng 3 | −3 | 3 | 18 |
| 5 | cột 1 | −6 | 6 | 30 |

Mấy cái chuông lúc thì bảo "khá hơn", lúc thì bảo "tệ hơn". Tổng cả bảng chỉ nói một câu "khá hơn". Một con số như vậy, tính cho cả tấm bảng ở mỗi lúc và không bao giờ đổi chiều, dù ta đi nước nào, miễn là đúng luật, gọi là một **nửa bất biến**. Có sách gọi là đơn biến. Ở Chương 2 ta đi tìm những con số giữ nguyên sau mỗi nước đi, gọi là bất biến. Nửa bất biến thì được phép thay đổi, nhưng chỉ theo một chiều. Cũng có nước đi mà nửa bất biến đứng yên, và trong chương này ta sẽ gặp hai con số như thế. Tổng cả bảng thì hơn mức ấy: lần gạt nào cũng tăng, và bây giờ ta cần đúng điều này.

## Vì sao không thể kéo dài mãi

"Cứ tăng mãi thì phải dừng chứ," Oliver nói.

Mới đúng một nửa. Số giây kể từ giữa trưa cũng cứ tăng, mà có chịu dừng bao giờ. Phải có cái gì chắn lại. Ở đây cái chắn lại là một trần nhà. Dù lật thế nào, một ô có số $6$ cũng chỉ góp được nhiều nhất là $6$. Nếu cả chín ô đều quay mặt dương ra, tổng sẽ là

$$2+3+1+1+6+6+5+2+6=32$$

và không bao giờ vượt quá $32$ được. Tổng cũng không thể nhích dần lên trần bằng những đoạn mỗi lúc một ngắn. Các tổng đều là số nguyên, nên $s$ ít nhất là $1$, và mỗi lần gạt nâng $T$ lên ít nhất $2$. Từ $4$ đến $32$ còn $28$, chỉ đủ chỗ cho nhiều nhất $28:2=14$ lần gạt. Oliver có chạy vụng đến đâu, thì chậm nhất là sau lần thứ mười bốn, cậu cũng hết cần để gạt.

![Hình 5. Tổng cả bảng sau mỗi lần gạt. Mỗi lần tăng ít nhất 2, và không lần nào chui qua được trần 32.](figs/05-vi.svg)

Còn một lý do thứ hai, chẳng cần đến số nguyên. Mỗi ô chỉ có hai mặt, nên tấm bảng có cả thảy $2^9=512$ kiểu. Nếu lần gạt nào $T$ cũng tăng, thì không kiểu nào quay lại được, vì quay lại tức là mang theo cái tổng cũ nhỏ hơn. Vậy sau nhiều nhất $511$ lần gạt thì chẳng còn kiểu nào chưa gặp. Con số này kém xa $14$, nhưng dùng được cho cả tấm bảng ghi toàn phân số.

Khi mọi thứ dừng lại, ta biết được gì? Chỉ dừng khi không còn cần nào mở khóa. Nghĩa là không chuông nào kêu, tức là không hàng nào, cột nào có tổng âm. Thế là ta biết thêm một điều về các bảng số, chẳng dính gì đến chuông. **Với bảng số nào cũng chọn được một số hàng và một số cột, đem đổi dấu cả hàng, cả cột, để cuối cùng không hàng nào, cột nào có tổng âm.** Bảng có bao nhiêu hàng, bao nhiêu cột cũng vậy. Với $m$ hàng và $n$ cột, gạt vào đâu thì tổng ở đó vẫn đổi từ $-s$ thành $s$, và tấm bảng vẫn chỉ có hữu hạn kiểu, cả thảy $2^{mn}$. Không ai phải đoán là những hàng nào, cột nào. Cứ gạt cho đến khi im, còn con số đang tăng thì bảo đảm là sẽ có lúc im.

## Điều mà tổng không nói

Alice lật chín tấm trở lại như lúc giữa trưa, rồi chỉ gạt đúng một cần, cần của cột 3. Cả sáu chuông im bặt. Tấm bảng lúc này giống hệt tấm bảng mà Oliver có được sau năm lần gạt. Cậu đứng nhìn cái cần ấy một lúc lâu, như người vừa bơi qua sông thì nhìn thấy cây cầu.

Tổng cả bảng không biết đường nào ngắn nhất. Ngay cả đường ấy dẫn đến đâu, tổng cũng không biết. Thử gạt hàng 2 trước, rồi cột 3, rồi cột 2: chuông cũng im hết, nhưng trên một tấm bảng khác.

![Hình 6. Hai tấm bảng yên lặng, cùng đi từ một chỗ. Ở tấm bên phải, tổng cả bảng chỉ là 10, còn hàng 1 có tổng đúng bằng 0, chẳng xúc phạm ai. Tổng từng hàng, từng cột ghi ở rìa.](figs/06-vi.svg)

Tổng của tấm bên phải đáng lẽ còn lớn hơn được, vì tấm bên trái có những $30$. Nhưng không cần nào mở khóa, nên chẳng ai gạt thêm được gì. Nửa bất biến hứa rằng ta sẽ dừng. Còn dừng ở chỗ tốt nhất hay không thì chẳng thấy hứa.

Lời hứa ấy còn phải dựa vào luật chơi. Bác Corbren nghe thấy chữ "khóa" thì không thích. Bác chậm rãi xách bình dầu đi từ cần này sang cần khác, và sau đó muốn gạt cần nào lúc nào cũng được. Oliver gạt hàng 1 trên tấm bảng đang yên. Tổng của hàng là $6$, nên tổng cả bảng tụt từ $30$ xuống $18$. Cậu gạt lần nữa, lại lên $30$. Cứ thế cậu có thể gạt đến bữa tối. Hễ được lật cả những hàng, những cột có tổng dương thì $T$ lên rồi lại xuống, và chẳng cho ta biết điều gì.

## Con đường đã đi

Vậy dấu hiệu để nhận ra loại bài này là: sửa chỗ này thì có khi hỏng chỗ kia. Khi ấy đừng chạy theo chỗ hỏng quanh tấm bảng. Hãy tìm một con số chung cho tất cả, xem mỗi nước đi đúng luật làm gì với con số ấy, rồi tìm cái trần hoặc cái sàn.

![Hình 7. Những việc phải làm, và mỗi việc cho ta điều gì.](figs/07-vi.svg)

::: {.verse}
**Lời của trần nhà**

| Cứ leo dọc, leo ngang,
| Ít ra cũng hai nấc,
| Mặc cho chuông kêu vang,
| Ta không hề nhúc nhắc.
|
| Bạn chẳng bao giờ xuống,
| Ta thì mãi đứng yên,
| Nên dù leo luống cuống
| Cũng hết chỗ mà lên.
:::

Bác Corbren vặn khóa lại như cũ. Trong yên lặng, nghe được một viên bi lăn trong cái máng dài nhất, rồi hai viên, rồi một tiếng cạch, như thể viên này vừa đẩy viên kia. Những thứ cứ xô đẩy nhau, viên này nhường chỗ lại làm phiền viên khác, thì có bao giờ nằm yên được không?

## Bí mật toán học

> **Nửa bất biến** của một quá trình là một con số tính được ở mỗi thế và không bao giờ đổi chiều: sau mỗi nước đi đúng luật, con số ấy thay đổi theo một chiều đã định hoặc đứng yên.
>
> **Để chứng minh là quá trình phải dừng** thì như thế chưa đủ. Con số phải thay đổi sau mọi nước đi, hoặc ít ra không thể đứng yên mãi. Lại phải có lý do khiến sự thay đổi không kéo dài vô tận.
>
> **Bảng số.** Một nước đi đổi dấu tất cả các số trong một hàng hay một cột có tổng âm $-s$. Khi ấy tổng $T$ của cả bảng tăng thêm $2s$, nên không lúc nào đứng yên.
>
> **Vì sao phải dừng.** $T$ không bao giờ lớn hơn $A$, tổng của các số sau khi bỏ dấu trừ. Nếu mọi số đều nguyên thì mỗi nước đi tăng ít nhất $2$, nên từ một bảng có tổng $T$ chỉ đi được nhiều nhất $\dfrac{A-T}2$ nước.
>
> **Khi các số không nguyên.** Tấm bảng chỉ có hữu hạn kiểu, và không kiểu nào quay lại, nên quá trình cũng phải dừng.
>
> **Lúc dừng** không còn hàng nào hay cột nào có tổng âm. Vậy bảng số nào cũng có một cách đổi dấu như thế.

Mũi tên trong truyện đọc là "trở thành". Số sau khi bỏ dấu trừ gọi là giá trị tuyệt đối, nên $A$ là tổng các giá trị tuyệt đối. Khi lật các ô, $A$ không đổi. Vậy $A$ là một bất biến, và chính $A$ làm trần nhà cho nửa bất biến $T$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Nửa bất biến | Tổng cả bảng, dưới sáu cái chuông | Thấy được sự tiến bộ mà từng hàng, từng cột không cho thấy |
| Kiểm tra nước đi | Sáu ô chẳng hay biết gì | Biết chắc lần nào cũng tăng, không chỉ trong ví dụ |
| Cái trần và mức tăng ít nhất | Cầu thang dưới trần nhà | Bảo đảm sẽ dừng, và chặn được số nước đi |
| Thế cũ không trở lại | 512 kiểu của một tấm bảng | Bảo đảm sẽ dừng, kể cả với phân số |
| Điều con số không nói | Hai tấm bảng yên lặng, 30 và 10 | Đừng tưởng chỗ dừng là chỗ tốt nhất |

## Thử nghĩ xem

1. Vì sao hàng có tổng $0$ thì chuông không kêu? Nếu cho phép lật cả những hàng như thế, lời hứa sẽ hỏng ở đâu?
2. Một tấm bảng khác có hàng trên là $-1$, $2$ và hàng dưới là $3$, $-5$. Có thể gạt nhiều nhất mấy lần?
3. Giả sử các số đều là bội của $0{,}5$, như $1{,}5$ hay $-0{,}5$. Mỗi lần gạt, tổng cả bảng tăng ít nhất bao nhiêu?

::: {.answers}
**Lời giải.** 1. Số $0$ không phải là số âm, nên chuông không có cớ gì để kêu. Nếu lật một hàng như thế, tổng của hàng vẫn là $0$ và tổng cả bảng không tăng. Khi ấy có thể lật đi lật lại mãi, và không ai dám hứa là sẽ dừng. 2. Tổng cả bảng là $-1$, còn trần là $1+2+3+5=11$. Khoảng cách là $12$, nên nhiều nhất là $6$ lần. 3. Lúc này tổng của mỗi hàng là một bội của $0{,}5$. Nếu âm thì tổng ấy nhiều nhất là $-0{,}5$, và tổng cả bảng tăng ít nhất $1$. Vậy lý do cũ vẫn dùng được, chỉ khác mức tăng ít nhất.
:::

## Ghi chú lịch sử

**Một hình ngũ giác ở Warsaw.** Ngày 9 tháng 7 năm 1986, tại Warsaw, kỳ thi Olympic Toán học Quốc tế ra một bài có cùng cốt lõi. Ở mỗi đỉnh của một ngũ giác đều có một số nguyên, và tổng năm số là số dương. Nếu ba số $x$, $y$, $z$ đứng liền nhau mà số ở giữa âm, ta được thay chúng bằng $x+y$, $-y$ và $z+y$. Cứ làm như thế chừng nào trong năm số còn một số âm. Câu hỏi là quá trình ấy có nhất định phải dừng không. Ở đây tổng chẳng giúp được gì, vì sau mỗi nước đi tổng vẫn như cũ. Phải tìm một con số khác khéo hơn, và trong phòng thí nghiệm ở cuối chương, bạn sẽ được xem một con số như thế đi xuống.

*Nguồn: Olympic Toán học Quốc tế, đề thi chính thức năm 1986, bài 3.*
