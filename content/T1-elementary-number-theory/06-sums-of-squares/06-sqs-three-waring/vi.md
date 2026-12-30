---
title: Những xe gạch cần hình vuông thứ tư
form: 2
quote: "Làng chúng tôi không nhảy. Chúng tôi xếp chồng. Yên tĩnh hơn hẳn, cho đến lúc đổ."
by: "Trưởng ngôi làng sau mỏ đá"
---

Trên sợi dây thứ tư của bác Rennagrun đang phơi bảy chiếc tất ướt.

Trước khi lát một sàn, bao giờ bác cũng căng một sợi dây quanh chỗ sẽ lát. Suốt ba mươi năm bác chỉ có hai sợi. Từ ngày có cái bánh thì bác có bốn, nhưng sợi thứ tư ít khi dùng đến, nên vợ bác căng nó sau nhà kho để phơi đồ. Hầu như ngày nào cũng tiện. Nhưng thỉnh thoảng lại có một xe gạch nhất định phải có sợi dây ấy, và bác đứng giữa bãi cỏ ôm một đống tất, chẳng biết để vào đâu.

"Tuần trước mười lăm viên: phải gỡ tất xuống. Hôm thứ hai thì hai mươi ba viên: lại phải gỡ tất xuống," bác nói. "Sáng nay mười bảy viên, bác gỡ xuống rồi mà hóa ra không cần. Giá có ai bảo cho bác biết *trước*."

Oliver đang cầm giúp hai chiếc, liền hỏi mười lăm và hai mươi ba giống nhau ở điểm gì. Những xe gạch nào không chịu nằm trên ba sàn?

## Chia cho tám

![Hình 1. Ba sợi dây đã sẵn sàng cho ba sàn. Sợi thứ tư ở sau nhà kho và đang bận.](figs/01-vi.svg)

Ở truyện 6.1, số dư khi chia cho $4$ đã trả lời mà ta không cần thử. Lần này chia cho $4$ thì chẳng thấy gì: ba bình phương có thể dư $0$, $1$, $2$ hoặc $3$. Nhưng hãy xem lại các bình phương và chia cho $8$.

Một sàn vuông cạnh lẻ gồm một viên ở giữa và bốn hình chữ nhật bằng nhau quanh nó, như ta đã thấy ở truyện 6.1. Hai cạnh của mỗi hình chữ nhật là hai số liền nhau, như $2$ và $3$ hay $3$ và $4$. Trong hai số ấy có một số chẵn, nên số viên của mỗi hình chữ nhật là chẵn, và bốn hình gộp lại là một bội của $8$. Vậy bình phương lẻ nào cũng dư $1$. Cạnh chẵn thì có dạng $2k$, bình phương là $4k^2$, dư $0$ nếu $k$ chẵn và dư $4$ nếu $k$ lẻ.

| Cạnh | Bình phương | Số dư khi chia cho $8$ |
|---|---|---:|
| số lẻ | $1,\ 9,\ 25,\ 49,\dots$ | $1$ |
| hai lần một số lẻ | $4,\ 36,\ 100,\dots$ | $4$ |
| hai lần một số chẵn | $0,\ 16,\ 64,\dots$ | $0$ |

Một bình phương chỉ có thể dư $0$, $1$ hoặc $4$. Hãy lấy ba số trong các số ấy và thử cộng cho ra $7$. Không có số $4$ nào thì nhiều nhất được $3$. Có một số $4$ thì được $4$, $5$ hoặc $6$. Có hai số $4$ thì đã là $8$, tức là lại về $0$ hoặc $1$. Có ba số $4$ thì được $12$, tức là $4$.

![Hình 2. Tám số dư trên mặt đồng hồ. Một bình phương dừng ở 0, 1 hoặc 4. Ba bình phương có thể dừng ở mọi vạch, chỉ trừ vạch 7.](figs/02-vi.svg)

*Xe gạch chia cho $8$ dư $7$ thì không lát được thành ba sàn.* Mười lăm và hai mươi ba dư $7$. Mười bảy dư $1$. Oliver phơi lại một chiếc tất lên dây.

## Hai mươi tám

Thứ ba đến một xe $28$ viên. Số này dư $4$, nên bác Rennagrun cứ để nguyên tất trên dây. Đến trưa bác đã thử đủ mọi cách với ba sợi, và một giờ chiều thì bác đi ra sau nhà kho.

Vậy $7$ không phải là cái bẫy duy nhất. Vì sao $28$ cần bốn sàn? Giả sử ba sàn là đủ, $28=x^2+y^2+z^2$. Chia cho $4$, mỗi bình phương dư $0$ hoặc $1$. Tổng của ba bình phương là bội của $4$, mà nếu có một, hai hay ba bình phương lẻ thì tổng dư $1$, $2$ hay $3$. Vậy không có bình phương lẻ nào. Cả ba cạnh đều chẵn, và sàn nào cũng chia được thành các ô hai nhân hai viên.

![Hình 3. Nếu một bội của bốn nằm được trên ba sàn thì mọi cạnh đều chẵn. Mỗi ô bốn viên coi như một viên lớn, và 28 trở thành 7.](figs/03-vi.svg)

Bây giờ hãy đếm ô thay vì đếm viên. Khi đó $7$ ô sẽ nằm trên ba sàn, mà điều ấy không thể có. Vậy $28$ cũng không thể. Theo cách ấy, $112=4\cdot28$ cũng hỏng, rồi $448$ cũng hỏng, và $60$ hỏng vì $15$. Xe nào không chịu ba sợi dây thì nhân với $4$ vẫn không chịu.

Đây là quy tắc: chia cho $4$ chừng nào còn chia hết. Nếu số còn lại chia cho $8$ dư $7$ thì phải gỡ tất xuống. Viết thành công thức, đó là các xe $n=4^a\,(8b+7)$, trong đó $a$ và $b$ là số nguyên và có thể bằng $0$.

## Tấm bản đồ có mười lăm chỗ sẫm

Cô bé Alice không hỏi quy tắc ấy có đúng không. Cô hỏi như thế đã *hết* chưa. Ta đã tìm được những xe không thể thiếu sàn thứ tư. Biết đâu còn những xe khác hỏng vì một lý do khác. Chẳng phải $21$ cũng có số dư rất đẹp mà vẫn không có hai sàn đấy sao? Thế là cô vẽ một tấm bản đồ.

![Hình 4. Các xe gạch từ 1 đến 100 và số sàn cần dùng. Mười lăm xe màu cam cần bốn sàn, và đó đúng là những xe của quy tắc.](figs/04-vi.svg)

| Số sàn cần dùng | Số xe từ $1$ đến $100$ |
|---:|---:|
| 1 | 10 |
| 2 | 33 |
| 3 | 42 |
| 4 | 15 |

Không có xe thứ mười sáu. Lần này vật cản ấy là vật cản duy nhất: *xe nào không có dạng $4^a(8b+7)$ thì lát được thành ba sàn.* Đây là một định lý đúng, nhưng tấm bản đồ không chứng minh được nó, và truyện này cũng không dám nhận là đã chứng minh. Chứng minh ấy khó hơn nhiều so với bốn sàn, dù hai câu nghe rất giống nhau. Bạn đã biết một lý do. Bốn bình phương nhân bốn bình phương lại ra bốn bình phương, nên chỉ cần lát được các số nguyên tố là đủ. Với ba bình phương thì không có quy tắc như vậy: $3$ và $21$ đều lát được ba sàn, còn $3\cdot21=63$ thì dư $7$ nên không lát được. Vậy chỉ lát được các số nguyên tố thì chưa đủ.

Bao lâu thì phải gỡ tất xuống một lần? Cứ $8$ xe thì có một xe dư $7$: đó là $7$, $15$, $23$ và các xe tiếp theo. Bốn lần các xe ấy cũng hỏng: $28$, $60$, $92$ và cứ thế, tức là $32$ xe thì có một. Rồi đến $112$, $240$, $368$ và cứ thế, $128$ xe thì có một. Cộng lại, ta được

$$\tfrac18+\tfrac1{32}+\tfrac1{128}+\cdots=\tfrac16$$

Vậy cứ sáu xe thì có một.

## Sau mỏ đá

Sau mỏ đá có một ngôi làng không ai nhảy cả. Ở đó người ta xây. Mỗi người gửi một viên gỗ có ghi tên ở mặt dưới, và người em họ của bác Rennagrun xếp các viên ấy thành những *khối lập phương*: $1$ viên, hoặc $2\times2\times2=8$, hoặc $3\times3\times3=27$, hoặc $64$. Không được thừa viên nào. Ở đó cần bao nhiêu khối lập phương thì đủ cho mọi xe?

Alice đoán là năm. Bình phương cần bốn, mà lập phương thì chỉ hơn bình phương một chút. Người em họ bèn cho cô xem xe hai mươi ba viên của mình.

![Hình 5. Hai mươi ba viên gỗ. Hai khối lập phương, mỗi khối tám viên, còn lại bảy viên lẻ, mỗi viên tự là một khối lập phương.](figs/05-vi.svg)

Khối lập phương $27$ viên đã quá lớn. Chỉ còn loại $8$ viên và loại $1$ viên. Hai lần tám là $16$, rồi còn bảy viên lẻ. Tất cả là chín khối lập phương, và cách nào khác cũng cần nhiều hơn nữa.

Vì sao $23$ lại tệ đến thế? Thêm một viên thành $24=3\cdot8$ thì ba khối lập phương là đủ. Nhưng trong $23$ chỉ có hai lần tám, còn lẻ $7$ viên. Không bao giờ lẻ quá $7$ viên, vì $8$ viên đã thành một khối. Còn khối lập phương tiếp theo, $27$ viên, thì quá lớn. Với lũy thừa nào cũng có cái bẫy như vậy:

| Lũy thừa | Các mảnh dùng được | Cái bẫy | Số mảnh cần dùng |
|---|---|---|---:|
| bình phương | $1$, $4$ | $7=1\cdot4+3\cdot1$ | $4$ |
| lập phương | $1$, $8$ | $23=2\cdot8+7\cdot1$ | $9$ |
| lũy thừa bậc bốn | $1$, $16$ | $79=4\cdot16+15\cdot1$ | $19$ |

Lũy thừa bậc bốn là $a\cdot a\cdot a\cdot a$. Lũy thừa ấy thì xây được cái gì, ở mỏ đá chẳng ai nói được. Nhưng vẫn có thể đặt câu hỏi, và Edward Waring đã đặt câu hỏi ấy năm 1770. Ông khẳng định $9$ lập phương và $19$ lũy thừa bậc bốn là luôn đủ, mà không đưa ra chứng minh. Cả hai lần ông đều đúng. Về chín lập phương, Arthur Wieferich công bố một chứng minh năm 1909. Trong đó có một chỗ sai, và Aubrey Kempner sửa lại năm 1912. Mười chín lũy thừa bậc bốn thì mãi đến năm 1986 mới được chứng minh. Và cũng năm 1909, David Hilbert chứng minh một điều đúng cho *mọi* lũy thừa cùng một lúc: bao giờ cũng có một số mảnh nào đó đủ cho tất cả các xe. Bài toán ấy gọi là **bài toán Waring**. Điều này chẳng hiển nhiên chút nào. Lũy thừa càng cao thì khoảng cách giữa $1$, $2^k$, $3^k$ và các số tiếp theo càng lớn, nên ta dễ sợ rằng số viên lẻ sẽ tăng mãi không thôi.

## Đủ cho tất cả, hay đủ kể từ một chỗ nào đó

Người em họ lấy ra một tờ danh sách mà ông ghi từ hồi còn học việc. Với mỗi xe, ông ghi đã cần bao nhiêu khối lập phương.

![Hình 6. Số khối lập phương ít nhất cho mỗi xe từ 1 đến 249. Chỉ có 23 và 239 cần chín.](figs/06-vi.svg)

Ông chỉ cần đến chín có hai lần: với $23$ và với $239$. Và người ta đã chứng minh rằng không có xe thứ ba như thế, dù có đi xa đến đâu. Chỉ có mười lăm xe cần tám khối lập phương, và xe cuối cùng là $454$. Sau đó thì bảy là luôn đủ.

Vậy ở đây có hai câu hỏi, và rất dễ nhầm câu này với câu kia. Bao nhiêu khối lập phương thì đủ cho *tất cả* các xe? Chín, vì có hai xe nhỏ cư xử không ra gì. Còn bao nhiêu thì đủ cho mọi xe *kể từ một chỗ nào đó*? Với bình phương thì cả hai câu đều có đáp số là bốn, vì $7$, $28$, $112$ và các số tiếp theo không bao giờ hết. Với lập phương thì chưa ai biết đáp số thứ hai. Nhiều nhất là bảy. Và ít nhất là bốn. Đó là nhờ số dư khi chia cho $9$:

| Cạnh | Lập phương | Số dư khi chia cho $9$ |
|---|---|---:|
| $3$, $6$, $9$ | $27$, $216$, $729$ | $0$ |
| $1$, $4$, $7$ | $1$, $64$, $343$ | $1$ |
| $2$, $5$, $8$ | $8$, $125$, $512$ | $8$ |

Các số sau cũng theo đúng như vậy, vì $(3k+1)^3=27k^3+27k^2+9k+1$ dư $1$, và tương tự, $(3k-1)^3$ dư $-1$, tức là $8$. Vậy mỗi lập phương bằng một bội của $9$ cộng với $0$, $1$ hoặc $-1$. Ba lập phương cộng lại thì hơn hay kém một bội của $9$ nhiều nhất là $3$. Xe dư $4$ hoặc $5$ cách bội gần nhất của $9$ đến $4$ đơn vị, nên ba lập phương không đủ.

Đáp số thứ hai là $4$, $5$, $6$ hay $7$? Năm 2015, câu hỏi này vẫn còn mở. Khi ấy Samir Siksek viết rằng người ta tin là bốn, và xe cuối cùng cần nhiều hơn bốn có lẽ là $7\,373\,170\,279\,850$.

Oliver thấy thật không chấp nhận được. Một câu hỏi về mấy viên gỗ mà không ai trả lời được sao? Giáo sư Abel chỉ hỏi lại: cậu định tìm câu trả lời bằng cách nào? Không thể thử hết các xe, và chưa tìm thấy vật cản thì chưa phải là chứng minh rằng không có vật cản.

Nhưng một vật cản *đã* tìm thấy thì đỡ được bao nhiêu công việc. Trước khi cho máy tính chạy mấy tuần liền để tìm ba lập phương có tổng bằng $n$, người ta chia $n$ cho $9$. Nếu dư $4$ hoặc $5$ thì cứ để máy tắt. Điều này đúng cả khi cho phép dùng số âm, vì lập phương của số âm cũng bằng một bội của $9$ cộng với $0$, $1$ hoặc $-1$.

## Con đường đã đi

![Hình 7. Số dư cho thấy điều gì không làm được. Mọi điều còn lại có làm được không thì lại là câu hỏi khác.](figs/07-vi.svg)

Bác Rennagrun đóng một tấm ván nhỏ lên nhà kho, ngay cạnh sợi dây thứ tư. Câu đầu là của bác, các câu sau là của vợ bác, chủ nhân những chiếc tất:

::: {.verse}
**Nội quy của sợi dây thứ tư**

| Ba dây thường đã đủ dùng,
| Dây tư phơi tất, ung dung giữa trời.
| Chia cho bốn được, chia rồi
| Lại chia cho bốn, đến hồi phải ngưng.
|
| Số còn lại ấy, xin đừng
| Quên chia cho tám, xem chừng dư bao.
| Dư ra đúng bảy thì nào,
| Tất đem gỡ xuống, cuộn vào giỏ mây.
:::

Xe tiếp theo có $92$ viên. Oliver chia cho bốn, được $23$. Cậu chia cho tám, lẳng lặng đi ra sau nhà kho, rồi quay lại với bảy chiếc tất và sợi dây.

Đến lúc này trong kho đã bày ra khá nhiều thứ: một cái khay bốn viên, một hộp cối xay gió, một cái bánh xe vênh, một địa chỉ, một cầu thang. Phải có ai đem ra thử hết một lượt mới được.

## Bí mật toán học

> **Ba bình phương (vật cản).** Nếu $n=4^a(8b+7)$ với $a,b\ge0$ nguyên thì $n$ không phải là tổng của ba bình phương.
>
> **Định lý (Legendre, Gauss; ở đây không chứng minh).** Mọi số nguyên $n\ge0$ khác đều là tổng của ba bình phương.
>
> **Bài toán Waring.** Với $k\ge2$, gọi $g(k)$ là số $s$ nhỏ nhất sao cho mỗi số nguyên dương là tổng của $s$ lũy thừa bậc $k$ của các số nguyên $\ge0$. Khi đó $g(k)$ hữu hạn với mọi $k$ (Hilbert, 1909), và $g(2)=4$, $g(3)=9$, $g(4)=19$.
>
> **Các số lớn.** Gọi $G(k)$ là số $s$ nhỏ nhất đủ cho mọi số kể từ một chỗ nào đó. Khi đó $G(2)=4$ và $4\le G(3)\le7$.

Cách đọc các ký hiệu: $4^a$ là tích của $a$ thừa số $4$, và $4^0=1$. Lũy thừa bậc $k$ là $x^k$, tức là tích của $k$ thừa số $x$. Lũy thừa có thể bằng $0$, nên "tổng của chín lập phương" nghĩa là chín hoặc ít hơn.

Chứng minh về vật cản là một phép xuống thang nhỏ. Nếu $n$ là bội của $4$ và là tổng của ba bình phương thì $n/4$ cũng vậy, vì các cạnh đều chia đôi được. Làm thế $a$ lần thì $8b+7$ sẽ là tổng của ba bình phương, mâu thuẫn với số dư khi chia cho $8$. Các cận dưới của $g$ là do những cái bẫy: nhỏ hơn $3^k$ chỉ có $1$ và $2^k$, và số ngay trước bội cuối cùng của $2^k$ cần nhiều mảnh nhất. Còn việc không số nào cần quá chín lập phương hay quá mười chín lũy thừa bậc bốn thì ở đây không chứng minh.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Bình phương chia cho $8$ dư $0$, $1$, $4$ | Mặt đồng hồ có ba vạch | Thấy ba sàn không bao giờ dư $7$ |
| Chia đôi ba cạnh chẵn | Các ô bốn viên | Đưa vật cản từ $7$ sang $28$ |
| $4^a(8b+7)$ | Mười lăm chỗ sẫm trên bản đồ | Biết khi nào cần sàn thứ tư |
| Cái bẫy ngay trước $3^k$ | Bảy viên gỗ lẻ | Thấy $4$, $9$ và $19$ từ đâu ra |
| Cho tất cả, hay kể từ một chỗ | Hai xe hỏng trong một danh sách dài | Phân biệt hai câu hỏi |
| Số dư khi chia cho $9$ | Chiếc máy tính cứ để tắt | Không tìm ở nơi không có gì |

## Thử nghĩ xem

1. Xe $240$ viên có cần sàn thứ tư không? Còn $2026$ thì sao?
2. Hãy viết tiếp bảng các cái bẫy cho lũy thừa bậc năm. Đó là xe nào, và cần bao nhiêu mảnh?
3. Oliver nói: "Xe chia cho $8$ dư $7$ thì cần bốn sàn. Vậy xe nhiều hơn một viên chắc chắn cũng cần bốn sàn." Hãy xem $8$, $16$, $24$ và $32$. Oliver nói có đúng không? Và có khi nào một xe và xe liền sau cùng cần bốn sàn không?

::: {.answers}
**Lời giải.** 1. $240=4\cdot60=16\cdot15$, mà $15$ chia cho $8$ dư $7$. Vậy có: phải gỡ tất xuống. Số $2026$ chẵn nhưng không là bội của $4$, nên để nguyên, và chia cho $8$ thì dư $2$. Ba sàn là đủ, và thật ra $2026=45^2+1^2$. 2. Trước $3^5=243$ chỉ có $1$ và $32$. Bội cuối cùng của $32$ trước $243$ là $224$, nên cái bẫy là $223=6\cdot32+31\cdot1$, và cần $37$ mảnh. 3. Không đúng. Các xe ấy cần một, hai hoặc ba sàn: $16$ là số chính phương, $8=4+4$ và $32=16+16$, còn $24=16+4+4$. Nhưng hai xe liền nhau có thể cùng cần bốn sàn, nếu một trong hai là bội của $4$: $111=8\cdot13+7$ và $112=16\cdot7$.
:::

## Ghi chú lịch sử

**Một người rất nhút nhát.** Edward Waring học y và thành bác sĩ năm 1767, nhưng đến năm 1770 thì ông đã bỏ nghề. Ông cận thị rất nặng và rất nhút nhát, mà làm bác sĩ như thế thì khổ. Ông còn là giáo sư toán ở Cambridge, và không giảng một bài nào. Năm 1770, ông viết rằng mỗi số nguyên dương là tổng của không quá chín lập phương, và của không quá mười chín lũy thừa bậc bốn. Ông không chứng minh, cũng không nói vì sao mình biết. Phải hơn hai trăm năm sau, toán học mới làm rõ được mọi chuyện. Chứng minh cho chín lập phương mà Wieferich công bố năm 1909 có một chỗ sai, và Kempner sửa lại năm 1912. Con số mười chín đến sau cùng, năm 1986, nhờ Balasubramanian và các đồng nghiệp.

*Nguồn: MacTutor, "Waring"; MathWorld, "Waring's Problem"; S. Siksek, "Every integer greater than 454 is the sum of at most seven positive cubes", arXiv 1505.00647 (2015).*

**Ba mươi ba.** Nếu cho phép cả lập phương của số âm, ta có thể hỏi những số nào là tổng của ba lập phương. $29=3^3+1^3+1^3$ thì tìm ra ngay, còn $32$ thì không thể, vì chia cho $9$ dư $5$. Số $33$ dư $6$, nên không có gì ngăn cản. Vậy mà suốt 64 năm không ai tìm ra ba lập phương ấy. Năm 2019, Andrew Booker cho một máy tính lớn chạy ba tuần, và kết quả là ba số $8\,866\,128\,975\,287\,528$, $-8\,778\,405\,442\,862\,239$ và $-2\,736\,111\,468\,807\,040$: tổng các lập phương của chúng bằng $33$. Booker nhảy cẫng lên vì vui ngay trong phòng làm việc. Người em họ sau mỏ đá đã xin bản kê số gỗ cần dùng.

*Nguồn: J. Pavlus, "Sum-of-Three-Cubes Problem Solved for 'Stubborn' Number 33", Quanta Magazine, 26 tháng 3 năm 2019.*
