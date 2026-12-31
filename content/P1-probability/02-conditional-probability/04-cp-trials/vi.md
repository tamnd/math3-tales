---
title: Người chơi trụ được bao lâu?
form: 2
quote: "Người ta gieo thì chúng tôi rơi. Chúng tôi chưa hứa với ai một mặt sáu nào cả."
by: "Hai con xúc xắc, trong bản tường trình gửi tòa"
---

Hôm thứ ba, người đứng ra kiện lại chính là ông quan tòa. Ông bước xuống khỏi chiếc ghế cao, đi vòng qua bàn, ngồi vào chiếc ghế thấp và tự thề trước mặt mình là sẽ nói sự thật. Tên vụ án là "Quan tòa kiện hai con xúc xắc". Suốt buổi ông phải lấy một tay giữ áo choàng, vì cái áo không còn chiếc cúc nào.

Chuyện xảy ra ở khách sạn. Buổi tối ở đó có một trò chơi, và người ta đặt bằng cúc áo, vì ai đã từng ngồi đơm cúc thì biết một chiếc cúc quý thế nào. Mỗi lần gieo hai con xúc xắc, người chơi trả một chiếc cúc. Nếu cả hai con cùng ra mặt sáu, người ấy lấy lại hết cúc của mình và được thêm một bữa sáng. Nếu hết cúc thì phải rửa bát.

Ông quan tòa đâu có chơi liều. Ông đã tính trước. Với một con xúc xắc, ông nói, ai cũng biết chỉ cần gieo bốn lần là khả năng ra mặt sáu đã quá nửa. Một đôi sáu thì hiếm gấp sáu lần, vì nó là một trong $36$ trường hợp chứ không phải một trong $6$. Vậy phải gieo gấp sáu lần, tức là $24$ lần. Mà áo của ông có đúng hai mươi tư chiếc cúc.

Ông gieo $24$ lần. Xúc xắc cho ông xem đủ mọi thứ mà xúc xắc có thể cho xem, chỉ trừ một đôi sáu. "Hai mươi lần rồi thì cũng phải đến lúc nó ra chứ," ông khai trước tòa, "nên bốn chiếc cúc cuối tôi đặt rất yên tâm." Ông yêu cầu phạt hai con xúc xắc vì tội thất hứa.

Ông không may, hay xúc xắc gian? Hay phép tính có chỗ nào sai?

## Đồng xu không nhớ gì

Trước hết là chuyện *đến lúc phải ra*. Alice xin một đồng xu, vì đồng xu chỉ có hai mặt. Cô tung nó ba lần. Có tám dãy có thể xảy ra.

Phải giả thiết điều gì? Rằng lần tung nào cũng có các xác suất như nhau, và không lần tung nào biết gì về các lần khác. Những lần tung như thế gọi là **các phép thử độc lập**. Đồng xu không nhớ được gì, nên giả thiết ấy hợp lý. Khi đó ta được phép nhân. Với một đồng xu tốt, mà sách vở gọi là cân đối, mỗi mặt có xác suất $\frac12$, vậy mỗi dãy nặng $\frac12\cdot\frac12\cdot\frac12=\frac18$. Ba lần sấp không hề khó xảy ra hơn sấp, ngửa, sấp. Dãy sau chỉ trông có vẻ ngẫu nhiên hơn.

Với một đồng xu bị méo thì các trọng số không bằng nhau. Cho mặt ngửa xác suất $\frac13$, mặt sấp $\frac23$. Ta vẫn nhân, từng lần tung một.

| Dãy | Đồng xu cân đối | Đồng xu méo | Có mấy dãy như thế |
|---|---:|---:|---:|
| ba ngửa | 1/8 | 1/27 | 1 |
| hai ngửa, một sấp | 1/8 | 2/27 | 3 |
| một ngửa, hai sấp | 1/8 | 4/27 | 3 |
| ba sấp | 1/8 | 8/27 | 1 |

Chẳng hạn với đồng xu méo, dãy sấp, ngửa, sấp nặng $\frac23\cdot\frac13\cdot\frac23=\frac4{27}$. Ở cột nào thì tám dãy cộng lại cũng nặng đúng $1$. Dãy dài hơn cũng tính như vậy. Cho mặt ngửa xác suất $p$. Mỗi lần ngửa góp một thừa số $p$, mỗi lần sấp góp một thừa số $1-p$. Vậy một dãy $n$ lần tung có $k$ lần ngửa thì nặng $p^k(1-p)^{n-k}$.

![Hình 1. Tám dãy của ba lần tung. Các thanh là trọng số của chúng, bên trái với đồng xu cân đối, bên phải với đồng xu méo.](figs/01-vi.svg)

Giờ thì đến chuyện *đến lúc*. Đồng xu cân đối vừa ra bốn lần sấp liền. Lần tới, khả năng ra ngửa là bao nhiêu? Có hai dãy năm lần tung bắt đầu như thế. Một dãy kết thúc bằng ngửa, một dãy bằng sấp. Cả hai đều nặng $\frac1{32}$. Cây thước gạch hết các dãy khác, và trong hai dãy còn lại, mỗi dãy có xác suất

$$\frac{1/32}{1/32+1/32}=\frac12.$$

![Hình 2. Bốn lần sấp đã qua. Còn lại hai dãy, nặng bằng nhau.](figs/02-vi.svg)

Vậy chẳng có gì *đến lúc phải ra* cả. Ta cảm thấy mặt ngửa phải đến, vì năm lần sấp liền là chuyện hiếm. Đúng là hiếm: một phần $32$. Nhưng bốn trong năm lần ấy đã xảy ra rồi. Trước lần tung đầu, năm lần sấp là chuyện đáng ngạc nhiên. Sau lần thứ tư, chỉ còn một lần tung để mà ngạc nhiên.

Còn đồng xu méo? Sau bốn lần sấp, hai dãy nặng $\left(\frac23\right)^4\cdot\frac13=\frac{16}{243}$ và $\left(\frac23\right)^4\cdot\frac23=\frac{32}{243}$. Chia cho tổng $\frac{48}{243}$, ta được $\frac13$ cho mặt ngửa và $\frac23$ cho mặt sấp, y như ở lần tung đầu. Trọng số của quá khứ, $\left(\frac23\right)^4$, có mặt ở cả tử lẫn mẫu, nên phép chia làm nó mất đi. Với xúc xắc cũng thế.

::: {.verse}
**Lần tung thứ năm**

| Bốn lần sấp, nối đuôi nhau,
| Đồng xu nào nhớ trước sau điều gì.
| Chẳng mang nợ, chẳng hứa chi,
| Lần sau hai mặt cũng y lần đầu.
:::

Sau hai mươi lần không ra đôi sáu nào, xác suất cho lần kế tiếp của ông quan tòa là $\frac1{36}$. Lúc bắt đầu ông cũng có đúng xác suất ấy, chỉ khác là khi đó ông còn nhiều cúc hơn.

## Chờ lần đầu tiên

Giả sử người chơi có vô hạn cúc áo. Khi nào thì người ấy trúng lần đầu? Trúng lần đầu ở lần gieo thứ $3$ chẳng hạn nghĩa là hai lần trước trượt, lần thứ ba trúng. Vậy ta nhân hai lần trượt với một lần trúng. Nói chung, nếu xác suất trúng là $p$ thì

$$\mathbb P(\text{lần đầu trúng là lần thứ }n)=(1-p)^{n-1}\,p.$$

| Lần đầu trúng là lần thứ | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| Mặt ngửa, p = 1/2 | 1/2 | 1/4 | 1/8 | 1/16 |
| Đôi sáu, p = 1/36 | 0,0278 | 0,0270 | 0,0263 | 0,0255 |

Số sau bao giờ cũng nhỏ hơn số trước, vì phải trượt thêm một lần nữa. Vậy nếu phải đoán đôi sáu đầu tiên ra ở lần nào, hãy đoán ngay lần thứ nhất, dù xác suất của nó chỉ là $\frac1{36}$.

Có thể nào chờ mãi mà không trúng không? Ta có thể viết ra một dãy toàn mặt sấp. Nhưng không bao giờ trúng thì khó hơn không trúng trong mười lần đầu, mà việc này chỉ có xác suất $\frac1{1024}$. Nó còn khó hơn không trúng trong một trăm lần đầu, và cứ tiếp như vậy. Các xác suất $(1-p)^n$ rồi sẽ nhỏ hơn mọi số dương mà bạn kể ra, nên xác suất không bao giờ trúng chỉ có thể là $0$. Xác suất $0$ không có nghĩa là không thể hình dung một dãy toàn mặt sấp. Ta đã gặp những biến cố như thế ở Chương 1. Nó có nghĩa là không còn trọng số dương nào, dù nhỏ đến đâu, dành cho dãy ấy.

![Hình 3. Số 1 được chia dần. Lần tung đầu lấy một nửa, lần thứ hai lấy một phần tư, phần còn lại cứ nhỏ đi.](figs/03-vi.svg)

Ở đây có một điều ta tạm tin. Ta đang nói về những dãy không có điểm dừng, mà với chúng thì không có bảng nào gồm các trường hợp nặng bằng nhau. Người ta chứng minh được rằng có đúng một cách đặt xác suất sao cho mọi đoạn đầu đều có trọng số như trên. Xem tập N6.

## Hai mươi tư chiếc cúc

Giờ đến phép tính của ông quan tòa. Trong $24$ lần gieo, "ít nhất một đôi sáu" có thể xảy ra theo rất nhiều kiểu: ở lần thứ nhất, ở lần thứ bảy, hai lần, ba lần. Không ai muốn ngồi cộng chừng ấy thứ. Nhưng biến cố đối thì chỉ có một kiểu trúng trượt duy nhất: cả $24$ lần đều trượt. Mỗi lần trượt với xác suất $\frac{35}{36}$, và các phép thử độc lập, nên

$$1-\left(\frac{35}{36}\right)^{24}\approx1-0{,}509=0{,}491.$$

Kém một nửa một chút! Vẫn phép tính ấy với một con xúc xắc và bốn lần gieo thì cho $1-\left(\frac56\right)^4=\frac{671}{1296}\approx0{,}518$. Chỗ này thì ông quan tòa biết đúng.

| Số cúc | Ít nhất một đôi sáu | Không đôi nào |
|---:|---:|---:|
| 6 | 0,156 | 0,844 |
| 24 | 0,491 | 0,509 |
| 25 | 0,506 | 0,494 |
| 36 | 0,637 | 0,363 |
| 100 | 0,940 | 0,060 |

Với $25$ chiếc cúc thì phần hơn đã nghiêng về phía ông. Buổi tối chưa bắt đầu, cái áo đã thiếu mất một chiếc cúc.

![Hình 4. Thêm mỗi chiếc cúc, xác suất có ít nhất một đôi sáu lại tăng. Nó vượt qua một nửa giữa 24 và 25.](figs/04-vi.svg)

Nhưng vì sao "hiếm gấp sáu lần thì phải gieo gấp sáu lần" lại sai? Hãy so một lần gieo một con xúc xắc với sáu lần gieo hai con. Một con ra mặt sáu với xác suất $\frac16\approx0{,}167$. Sáu lần gieo kia, mỗi lần có $\frac1{36}$, mà sáu lần $\frac1{36}$ cũng là $\frac16$. Nhưng chỉ được cộng xác suất khi các biến cố xung khắc, còn ở đây trong cùng sáu lần gieo ấy có thể ra tới hai đôi sáu. Cộng như thế thì buổi tối ấy bị tính gấp đôi. Xác suất đúng chỉ là $1-\left(\frac{35}{36}\right)^6\approx0{,}156$. Vậy sáu lần gieo hai con thì hơi kém một lần gieo một con. Hai mươi tư lần gieo là bốn nhóm như thế, đem so với bốn lần gieo một con, và phần hụt ấy đủ kéo $0{,}518$ xuống còn $0{,}491$.

::: {.verse}
**Đếm kiểu trượt**

| Muốn xem có trúng lần nào,
| Đừng đem từng kiểu cộng vào, rối tung.
| Tính riêng kiểu trượt tới cùng,
| Một trừ số ấy là dùng được ngay.
:::

Phép tính này cũng trả lời cho niềm hy vọng của nhiều người chơi. Gieo ba mươi sáu lần, mỗi lần một phần ba mươi sáu, vậy thế nào cũng trúng một lần chứ? Trong $36$ lần gieo, xác suất không có đôi sáu nào là $0{,}363$, quá một phần ba. Dù có bao nhiêu cúc thì cũng không ai chắc chắn được.

## Xúc xắc có gian không?

Vẫn còn đơn kiện. Bây giờ tòa đã biết phải hỏi thế nào: nếu xúc xắc cân đối thì chuyện $24$ lần không ra đôi sáu có gì đáng ngạc nhiên không? Nó xảy ra với xác suất $0{,}509$. Cứ một trăm ông quan tòa vào chơi thì hơn nửa số ông ra về với cái áo không cúc. Đó chưa phải là chứng cứ chống lại ai.

| Số lần không ra đôi sáu | Xác suất nếu xúc xắc cân đối | Nên nghĩ gì |
|---:|---:|---|
| 24 | 0,509 | một buổi tối bình thường |
| 100 | 0,060 | một tuần xui xẻo |
| 200 | 0,0036 | cho tôi xem hai con xúc xắc |

![Hình 5. Xúc xắc cân đối mà trượt lâu đến thế thì hiếm đến đâu. Sau 200 lần trượt, đã đến lúc xem lại xúc xắc.](figs/05-vi.svg)

Phải cẩn thận với con số $0{,}0036$. Đó là xác suất trượt cả $200$ lần, biết rằng xúc xắc cân đối. Nó không phải là xác suất xúc xắc cân đối, biết rằng đã trượt $200$ lần. Muốn tính số sau còn phải biết xúc xắc gian có hay gặp không, cũng như trước kia phải biết số xe vàng. Nhưng sau $200$ lần trượt, ta có thể ngờ những gì mình đã đưa vào phép tính. Con số $\frac1{36}$ là một giả thiết. Có thể một con xúc xắc có hai mặt năm mà không có mặt sáu. Khi ấy xác suất cho lần sau là $0$. Nếu xúc xắc cân đối, lần sau vẫn là $\frac1{36}$ như mọi khi. Trường hợp nào thì đôi sáu cũng chẳng *đến lúc phải ra*, và trường hợp nào cũng không nên đặt thêm.

## Con đường đã đi

![Hình 6. Từ ba lần tung đồng xu đến một cái áo không cúc.](figs/06-vi.svg)

Ông quan tòa trở về chiếc ghế cao và cân nhắc những lời người đi kiện đã nói. Hai con xúc xắc được tha. Người đi kiện bị phạt rửa bát, và ông nhận án, dù thấy vị quan tòa này hơi nghiêm. Rửa xong hai mươi tư cái nồi thì khách sạn trả lại cúc, và người thợ may đơm thêm chiếc thứ hai mươi lăm, ở mặt trong áo, nơi không ai trông thấy.

Viên thư ký ôm tập hồ sơ mà không biết cất đâu. Vụ nào khép lại thì hồ sơ xuống hầm. Nhưng ông quan tòa đã nhìn hai con xúc xắc với vẻ trầm ngâm quá. Ông có chơi nữa không? Và làm sao biết được một việc sẽ không bao giờ xảy ra nữa, trong tất cả những buổi tối còn chưa tới?

## Bí mật toán học

> **Các phép thử độc lập:** một phép thử được lặp lại, lần nào cũng với các xác suất như nhau, và mọi lần đều độc lập. Nếu xác suất thành công là $p$ thì một dãy định trước gồm $n$ lần với $k$ lần thành công có xác suất $p^k(1-p)^{n-k}$.
>
> **Không có trí nhớ:** dù $n$ lần đầu cho kết quả gì, lần kế tiếp vẫn thành công với xác suất $p$.
>
> **Lần thành công đầu tiên** là lần thứ $n$ với xác suất $(1-p)^{n-1}p$. Nếu $p>0$ thì tất cả các xác suất này có tổng bằng $1$, và "không bao giờ" có xác suất $0$.
>
> **Ít nhất một lần thành công** trong $n$ lần có xác suất $1-(1-p)^n$.

Hãy đọc $p^k$ là "$k$ thừa số $p$, mỗi lần thành công một thừa số", và đọc $(1-p)^{n-k}$ như thế cho những lần thất bại. Các quy tắc này đi kèm với giả thiết. Nếu các lần thử ảnh hưởng lẫn nhau, hoặc nếu $p$ thay đổi dọc đường, thì không được dùng.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Trọng số của một dãy | Tám dãy đồng xu | Tính với các phép thử độc lập |
| Không có trí nhớ | Bốn lần sấp, còn lại hai dãy | Không đặt thêm chỉ vì tưởng "đến lúc" |
| Lần thành công đầu tiên | Chiếc bánh, mỗi lần tung ăn một phần | Phải chờ bao lâu |
| Ít nhất một lần | Tính kiểu trượt rồi lấy 1 trừ đi | Cái áo có 24 chiếc cúc |
| Nghi ngờ xúc xắc | 200 lần trượt | Biết khi nào không nên tin giả thiết nữa |

## Thử nghĩ xem

1. Tung một đồng xu cân đối. Xác suất để mặt ngửa đầu tiên ra đúng ở lần thứ $4$ là bao nhiêu? Đó là dãy nào?
2. Gieo một con xúc xắc đến khi ra mặt sáu. Xác suất phải gieo hơn sáu lần là bao nhiêu?
3. Alice và Oliver thay nhau tung một đồng xu cân đối, Alice tung trước. Ai ra mặt ngửa trước thì thắng. Chơi như thế có công bằng không?

::: {.answers}
**Lời giải.** 1. Chỉ có dãy sấp, sấp, sấp, ngửa. Dãy ấy nặng $\left(\frac12\right)^4=\frac1{16}$. 2. Hơn sáu lần nghĩa là cả sáu lần đầu đều trượt: $\left(\frac56\right)^6\approx0{,}335$, khoảng một phần ba. 3. Không. Alice thắng nếu mặt ngửa đầu tiên ra ở lần thứ $1$, $3$, $5$ và cứ thế, với xác suất $\frac12+\frac18+\frac1{32}+\cdots$. Oliver thắng với xác suất $\frac14+\frac1{16}+\frac1{64}+\cdots$. Mỗi số hạng trong tổng này bằng một nửa số hạng tương ứng của Alice, nên xác suất của Oliver bằng một nửa của Alice. Hai người cộng lại là $1$, vậy Alice có $\frac23$, Oliver có $\frac13$.
:::

## Ghi chú lịch sử

**Điều chướng nhất.** Từ rất lâu trước ông quan tòa, một tay chơi thông minh đã mắc đúng cái lỗi ấy. Mùa hè năm 1654, Blaise Pascal viết thư cho Pierre de Fermat về một ông de Méré. Ông này thấy rằng nhận gieo ra mặt sáu với một con xúc xắc trong bốn lần thì có lợi, "như 671 so với 625". Vậy mà nhận gieo ra đôi sáu trong 24 lần thì bất lợi, dù $24$ so với $36$ cũng như $4$ so với $6$. "Đó là điều chướng nhất đối với ông ấy," Pascal viết. Ông ta bảo các định lý mâu thuẫn với nhau và số học thì "điên rồi". Pascal viết thêm rằng Fermat sẽ dễ dàng thấy được lý do.

*Nguồn: "Fermat and Pascal on Probability", bản dịch tiếng Anh các bức thư, Đại học York, Khoa Toán.*

**Đồng xu có nhớ mình bắt đầu ra sao không?** František Bartoš cùng nhiều người khác đã tung bằng tay những đồng xu của $46$ loại tiền, tổng cộng 350 757 lần, và ghi lại từng kết quả. Mặt ngửa ra trong $0{,}500$ tổng số lần tung. Nhưng đồng xu hay rơi đúng vào mặt đang ngửa lên trước khi tung hơn một chút: $0{,}508$ số lần. Một mô hình vật lý về cách đồng xu chao đảo trong không khí đã dự đoán gần như thế. Nếu trước khi tung ta không nhìn xem mặt nào ở trên thì ta chẳng nhận ra gì.

*Nguồn: F. Bartoš và các cộng sự, "Fair coins tend to land on the same side they started: Evidence from 350,757 flips", arXiv:2310.04153.*
