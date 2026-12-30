---
title: Đường về từ tiếng vọng
form: 2
quote: "Tôi hỏi hang xem ai đã gọi. Hang đáp: một người, nhân với chính người ấy."
by: "Gunnakarr, lúc ăn sáng"
---

Sáng ra, cổng 5 của gian 41 mở toang, ổ rơm phía sau đã bị ăn sạch, mà không ai trông thấy gì. "Một trong các cô các cậu đây thôi," bác Gunnakarr bảo đàn dê. Bác chăn bốn mươi con dê, mỗi con đeo ở cổ một cái chuông có ghi số, từ 1 đến 40. Ban đêm, thỉnh thoảng có con rung số của mình vào trong gian. Gian bình phương số ấy rồi giữ lại số dư modulo $41$, và cổng mang số dư đó mở ra. Vậy số của con dê đã rung chuông, bình phương lên rồi chia cho $41$, phải dư $5$.

Đây không phải lần đầu. Đêm hôm trước là cổng 2 của gian 23.

Oliver lấy ra một cuốn sổ, vì cậu từng đọc truyện thám tử. Cậu muốn hỏi từng con dê một. Cô bé Alice thì chẳng muốn hỏi ai. Mỗi cổng có hai người gọi, một số và số đối xứng với nó. Liệu có thể tính ra hai kẻ tình nghi chỉ từ một tiếng vọng?

![Hình 1. Buổi sáng ở gian 41. Cổng 5 đang mở, và đàn dê mang số trên chuông.](figs/01-vi.svg)

::: {.verse}
**Buổi hỏi cung**

| Một rằng: "Cổng một tôi vào."
|     Hai rằng: "Cổng bốn lúc nào cũng tôi."
| Ba: "Tôi gọi chín mà thôi."
|     Bốn: "Tôi mười sáu, xong rồi lại nhai."
|
| Mười ba ngậm cỏ, vểnh tai,
|     Mắt nhìn chỗ khác như ai gọi mình.
| Đêm qua ai gọi thình lình,
|     Cổng năm còn mở, rung rinh tới giờ?
:::

## Nửa dễ của các gian

Ta bắt đầu với vụ cũ hơn: gian 23, tiếng vọng $2$. Theo phép thử trong câu chuyện thứ hai, cổng $a$ mở được nếu nửa vòng đưa số $a$ về $1$. Ở đây nửa vòng là $11$ bước, nên $2^{11}\equiv1\pmod{23}$. Bây giờ nhân cả hai vế với $2$:

$$2^{12}\equiv2\pmod{23}.$$

Mà $12$ là số chẵn. Vậy $2^{12}$ là bình phương của $2^6$, và chính $2^6$ là một người gọi. Đó là $64=2\cdot23+18$. Người gọi là $18$, hoặc số đối xứng là $5$. Hãy kiểm tra: $18^2=324=14\cdot23+2$. Cả hai con dê đều khai là lúc ấy đang ngủ.

![Hình 2. Mười hai thừa số 2 trong gian 23. Mười một thừa số nhân lại được 1, nên cả mười hai được 2. Hai nửa bằng nhau làm thành một bình phương.](figs/02-vi.svg)

Toàn bộ mẹo chỉ có thế. Cổng mở mang số $a$, mà $a$ thì bằng $a\cdot1$. Trong gian, số $1$ này là một lũy thừa của $a$, và nhờ đó số các thừa số trở thành chẵn. Trong gian $p$, mẹo này dùng được nếu nửa vòng thêm một, tức là $\frac{p-1}{2}+1=\frac{p+1}{2}$, chia đôi được. Đó là những gian chia cho $4$ dư $3$, và ở đó người gọi là $a^{(p+1)/4}$.

Mẹo này không nhận ra khi cổng đóng. Lấy số $5$ trong gian 23. Lũy thừa $5^6$ là $8$, mà $8^2=64$ chia cho $23$ dư $18$, tức là $-5$ chứ không phải $5$. Vì thế, tính xong ta luôn bình phương lên để xem lại.

## Một lần thử thừa ra số chín

Bây giờ đến gian 41 và tiếng vọng $5$. Nửa vòng là $20$, thêm một là $21$. Số này không chia đôi được. Oliver đặt bút xuống, nhưng biết đâu một đoạn ngắn hơn của vòng cũng đủ dùng. Lấy $40$ bước của cả vòng rồi chia đôi cho đến khi không chia được nữa: $40$, $20$, $10$, $5$. Ta dừng ở $5$, vì $5$ là số lẻ. Mà số lẻ thêm một thì thành số chẵn, nên sáu thừa số chia được thành hai nửa bằng nhau. Ta cứ coi như $5^5$ bằng $1$, rồi đặt $x=5^3$. Khi ấy

$$x^2=5^6=5\cdot5^5.$$

Nếu $5^5$ đúng là $1$ thì $x^2$ là $5$, và $x$ là người gọi. Nhưng $5^5=3125=76\cdot41+9$, chia cho $41$ dư $9$. Vì thế ta chỉ có:

$$x=5^3=125\equiv2,\qquad x^2=4\equiv5\cdot9\pmod{41}.$$

Ta muốn $x^2\equiv5$ mà lại được $5\cdot9$. Oliver định tẩy đi. Nhưng một lần thử sai vẫn đáng giữ lại nếu ta biết sai bao nhiêu. Lần này ta thừa ra một thừa số $9$, và số $9$ ấy chính là lũy thừa $5^5$ mà ta đã coi như bằng $1$. Ta gọi số đó là **thừa số sai lệch**. Nếu tìm được một số $u$ sao cho $9\cdot u^2\equiv1$ thì $x\cdot u$ là người gọi, vì bình phương của $x\cdot u$ là $5\cdot9\cdot u^2\equiv5$.

| Số thử | Bình phương | Thừa số sai lệch |
|---|---|---|
| 2 | 4 | 9 |
| 2 · u | 4 · u · u | 9 · u · u, số này phải bằng 1 |

Phải chăng ta chỉ đổi một câu đố lấy một câu đố khác? Không, vì $9$ không phải là một số bất kỳ. Bình phương lên: $81\equiv-1$. Bình phương lần nữa: $1$. Chỉ sau vài lần bình phương ta đã về $1$, vì $9^4=5^{20}\equiv1$. Những số như thế rất hiếm. Bình phương ba lần liền thì được lũy thừa bậc tám, mà modulo một số nguyên tố, phương trình bậc $8$ có nhiều nhất $8$ nghiệm. Vì thế trong gian này có nhiều nhất tám số có lũy thừa bậc tám bằng $1$, và $9$ là một trong số đó.

## Nhờ một cánh cổng đóng mãi

Muốn thấy các số ấy theo thứ tự, ta cần một cổng đóng. Trong gian 41, cổng 3 đóng. Nâng $3$ lên đúng lũy thừa lúc nãy, $3^5=243\equiv38$, rồi cho $38$ bước đi:

| Bước | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| Lũy thừa của 38 | 1 | 38 | 9 | 14 | 40 | 3 | 32 | 27 | 1 |

Sau $8$ bước ta về lại số $1$. Không thể về sớm hơn, và lý do là cổng 3 đóng. Ở giữa đường, sau $4$ bước, là $38^4=3^{20}$, và số này bằng $-1$, vì phép thử cho $-1$ với cổng đóng. Giả sử ta về $1$ khi chưa đủ $8$ bước. Khi ấy đường đi gồm những vòng nhỏ dài bằng nhau, và $8$ bước là một số nguyên vòng nhỏ. Mỗi vòng nhỏ dài $1$, $2$ hoặc $4$ bước, mà dài bao nhiêu trong ba số ấy thì sau $4$ bước ta cũng đứng ở $1$. Nhưng ở đó lại là $-1$.

Vậy các bước đi vẽ thành một mặt đồng hồ có đúng tám vạch khác nhau. Có nhiều nhất tám số mang lũy thừa bậc tám bằng $1$, và ở đây đã có đủ tám. Ngoài chúng ra không còn số nào nữa, nên thừa số sai lệch phải nằm trên mặt đồng hồ. Đây rồi, ở vạch $2$.

![Hình 3. Mặt đồng hồ tám vạch. Thừa số sai lệch 9 đứng ở vạch 2, còn 6 bước nữa mới về 1. Người gọi nhận một nửa số bước ấy.](figs/03-vi.svg)

Từ vạch $2$ đến cuối còn $6$ bước. Ta cho số thử đi thêm một nửa, tức là $3$ bước: nhân số thử với $38^3\equiv14$. Khi ấy bình phương của số thử đi thêm $6$ bước, và thừa số sai lệch về đến $1$. Số thử mới chính là người gọi:

$$2\cdot14=28,\qquad28^2=784=19\cdot41+5.$$

Hai kẻ tình nghi là $28$ và $41-28=13$. Đêm ấy con dê số 28 ngủ dưới làng. Còn con dê số 13, già nhất đàn, thì có một cọng rơm dính trong râu.

Nếu thừa số sai lệch đứng ở một vạch lẻ thì sao? Khi ấy thì chịu, không chia đôi được. Nhưng chuyện đó không thể xảy ra. Ở vạch $k$ là số $38^k$, và lũy thừa bậc bốn của số này là $(38^4)^k=(-1)^k$. Với thừa số sai lệch, lũy thừa bậc bốn là $5^{20}\equiv1$, vì cổng 5 mở. Vậy $k$ chẵn. Cổng mở cho ta vạch chẵn, còn cổng đóng cho ta mặt đồng hồ.

Dùng một cổng mở thì mặt đồng hồ quá nhỏ. Với cổng mở, phép thử cho $1$, nên muộn nhất là sau $4$ bước ta đã về $1$. Cổng 2 ở đây mở, và $2^5=32$ đi qua $32$, $40$, $9$, $1$. Trên mặt đồng hồ bốn vạch ấy, $9$ đứng ở vạch $3$. Chỉ còn thiếu một bước, mà một bước thì không chia đôi được.

![Hình 4. Vòng đi của 32 chỉ có bốn vạch. Thừa số sai lệch đứng ở vạch 3, và một bước còn thiếu thì không chia đôi được.](figs/04-vi.svg)

## Khi mặt đồng hồ quá lớn, không nhìn hết được

Tám vạch thì ta viết ra được. Nhưng nếu $p-1$ chia đôi được đến một trăm lần thì số vạch còn nhiều hơn số hạt cát trên một bãi biển. Khi ấy ta không đi tìm vạch nữa. Ta sửa số thử từng lượt, và mỗi lượt đưa thừa số sai lệch về gần $1$ hơn.

Hãy đếm xem sau bao nhiêu lần bình phương thì thừa số sai lệch về $1$. Với $9$ là hai lần: lần đầu ra $-1$, lần sau ra $1$. Ngay trước số $1$ bao giờ cũng là $-1$, vì cổng 1 chỉ có hai người gọi là $1$ và $-1$.

Bây giờ ta tìm một người giúp việc trên vòng đi của cổng đóng. Ta muốn một số $b$ mà bình phương $b^2$ cũng cần đúng hai lần bình phương nữa mới về $1$. Số $38$ cần ba lần, vì nó đi đến $9$, đến $-1$ rồi đến $1$. Vậy ta lấy $b=38$, và $b^2\equiv9$ cần hai lần. Số thử mới là $x\cdot b$. Bình phương của số thử mới là $x^2\cdot b^2$, nên thừa số sai lệch mới bằng thừa số cũ nhân với $b^2$.

Vì sao thừa số mới lại tốt hơn? Hãy bình phương nó một lần. Thừa số cũ thành $-1$, và $b^2$ cũng thành $-1$. Tích của chúng thành $(-1)\cdot(-1)=1$. Thế là thừa số mới chỉ cần nhiều nhất một lần bình phương, trong khi thừa số cũ cần hai lần. Rồi ta lại làm như vậy với một số $b$ mới. Lần này $b^2$ phải cần một lần, nên $b$ phải cần hai lần, và $38^2\equiv9$ là một số như thế. Khi thừa số sai lệch bằng $1$ thì ta dừng.

| Lượt | Lấy $b$ | Số thử $x$ | Thừa số sai lệch | Số lần bình phương để về 1 |
|---|---|---|---|---|
| đầu | | 2 | 9 | 2 |
| 1 | 38, và b · b ≡ 9 | 2 · 38 ≡ 35 | 9 · 9 ≡ 40 | 1 |
| 2 | 9, và b · b ≡ 40 | 35 · 9 ≡ 28 | 40 · 40 ≡ 1 | 0 |

![Hình 5. Hai lượt sửa. Mỗi lượt nhân số thử với b và nhân thừa số sai lệch với b · b. Mỗi lượt bớt đi ít nhất một lần bình phương, và khi còn 0 lần thì đã tìm ra người gọi.](figs/05-vi.svg)

Đây là **thuật toán Tonelli-Shanks**. Nếu $p-1$ chia đôi được $s$ lần thì $s-1$ lượt là đủ. Thừa số sai lệch là $a^q$, trong đó $q$ là phần lẻ của $p-1$. Sau $s-1$ lần bình phương, ta được $a$ với số mũ nửa vòng, và với cổng mở thì đó là $1$. Vậy lúc đầu ta cần nhiều nhất $s-1$ lần bình phương, và mỗi lượt bớt được ít nhất một lần. Trong gian 41, $s$ là $3$, và ta đã đi hai lượt. Với một số nguyên tố dài hàng trăm chữ số, máy tính chỉ cần một thoáng.

## Một chút may mắn

Còn thiếu một thứ. Ai chỉ cho ta một cổng đóng? Theo câu chuyện trước, cổng 2 đóng nếu $p$ chia cho $8$ dư $3$ hoặc $5$. Nhưng $41$ chia cho $8$ dư $1$, và cổng 2 mở.

Oliver nhắm mắt rồi chỉ bừa vào một cánh cổng. Cậu chỉ định đùa, thế mà đó lại đúng là cách làm. Một nửa số cổng là đóng, và phép thử trong câu chuyện thứ hai cho biết ngay ta gặp loại nào. Trung bình chỉ cần hai lần chỉ. Cũng như với đồng xu: tung một trăm lần thì được chừng năm mươi mặt ngửa, tức là cứ hai lần tung lại được một. Trượt hai mươi lần liền thì khoảng một triệu lượt mới gặp một.

![Hình 6. Bốn mươi cánh cổng của gian 41. Một nửa đóng, nên chỉ tay vào chỗ nào thì trung bình cứ hai lần lại gặp một cổng đóng.](figs/06-vi.svg)

Gặp may mắn ở nơi này kể cũng lạ. Câu hỏi chẳng dính gì đến ngẫu nhiên, và đáp số cuối cùng thì chắc chắn, vì ta bình phương lên kiểm tra được. Tính đến tháng 12 năm 2026, chưa ai chứng minh được có một phương pháp không cần may mắn mà vẫn nhanh với mọi cổng trong mọi gian. Các nhà toán học tin rằng có phương pháp như vậy, vì cổng đóng đầu tiên hình như không bao giờ ở xa. Xa đến đâu là câu hỏi dành cho câu chuyện cuối của chương này.

## Con đường đã đi

![Hình 7. Các bước của câu chuyện.](figs/07-vi.svg)

::: {.verse}
**Giữ lại lần thử sai**

| Thử sai, đừng xóa vội,
| Chỉ thừa ra số chín.
| Ai vẽ đồng hồ cho?
| Chính cánh cổng đóng kín.
|
| Chín đứng ở vạch hai,
| Sáu bước nữa về nhà.
| Người gọi đi một nửa,
| Đếm khẽ: một, hai, ba.
|
| Đồng hồ to quá cỡ
| Thì sửa từng lượt thôi.
| Mỗi lượt sai ít lại.
| Dê mười ba nhận rồi.
:::

Bác Gunnakarr thay cho con dê số 13 một cái chuông nhỏ hơn và một sợi dây dài hơn. Rồi bác sực nhớ đến gian 77 trên cao. Có những buổi sáng, bốn con dê khác nhau ở đó đổ lỗi cho nhau về cùng một cánh cổng. Sao lại bốn? Cỡ của gian ấy là $7\cdot11$.

## Bí mật toán học

> **Những số nguyên tố dễ.** Cho $p\equiv3\pmod4$ là số nguyên tố và $a$ là một thặng dư bậc hai modulo $p$. Khi ấy $x=a^{(p+1)/4}$ là một nghiệm của $x^2\equiv a\pmod p$.
>
> **Tonelli-Shanks.** Cho $p$ là số nguyên tố lẻ, $p-1=2^sq$ với $q$ lẻ, và $a$ là một thặng dư bậc hai. Đặt $x=a^{(q+1)/2}$ và $t=a^q$. Khi ấy $x^2\equiv a\,t$. Gọi $z$ là một phi thặng dư bậc hai và $c=z^q$. Các lũy thừa của $c$ là $2^s$ số khác nhau, và $t$ là một lũy thừa bậc chẵn của $c$. Nếu $t\equiv c^{2k}$ thì $x\cdot c^{-k}$ là một căn của $a$.
>
> **Các lượt.** Ta tìm được số để sửa sau nhiều nhất $s-1$ lượt. Mỗi lượt làm giảm số lần bình phương cần để đưa $t$ về $1$.
>
> **Phi thặng dư.** Một nửa các số $1,\dots,p-1$ là phi thặng dư, nên nếu chọn ngẫu nhiên thì trung bình sau hai lần ta gặp một số như thế.

Ở đây $c^{-k}$ nghĩa là chia cho $c^k$ modulo $p$. Trên mặt đồng hồ, đó là lùi lại $k$ bước. Với $41$, ta có $s=3$, $q=5$, $c=38$ và $t=9=c^2$. Từ vạch $0$ lùi một bước là đến vạch $7$. Ở đó có số $27$, và $2\cdot27\equiv13$ là kẻ tình nghi còn lại.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Nửa vòng thêm một | Mười hai thừa số chia thành hai bó sáu | Tìm căn ngay nếu $p$ chia cho 4 dư 3 |
| Thừa số sai lệch | Một lần thử thừa ra số 9 | Giữ lần thử sai lại để sửa |
| Mặt đồng hồ của cổng đóng | Tám vạch, số 9 ở một vạch chẵn | Chia đôi quãng đường còn thiếu |
| Các lượt sửa | Mỗi lượt bớt một lần bình phương | Sửa mà không cần nhìn cả mặt đồng hồ lớn |
| May mắn | Nhắm mắt chỉ vào một cánh cổng | Tìm nhanh một phi thặng dư |

## Thử nghĩ xem

1. Trong gian 31, cổng 2 mở. Hai người gọi được cổng ấy là ai?
2. Trong gian 13, tiếng vọng là $3$. Phần lẻ của $12$ là $3$, nên số thử là $3^2$. Thừa số sai lệch là bao nhiêu?
3. Trong gian 13, tiếng vọng là $10$, số thử là $10^2\equiv9$. Thừa số sai lệch là $10^3\equiv12$. Cổng 2 đóng, và $2^3=8$ đi qua $8$, $12$, $5$, $1$. Hãy sửa số thử.

::: {.answers}
**Lời giải.** 1. $31$ chia cho $4$ dư $3$, nên ta lấy $2^{32/4}=2^8=256\equiv8$. Đúng là $8^2=64=2\cdot31+2$. Hai người gọi là $8$ và $23$. 2. $3^3=27\equiv1$. Số thử đúng ngay từ đầu: $9^2=81=6\cdot13+3$. 3. Thừa số sai lệch $12$ đứng ở vạch $2$ của mặt đồng hồ $4$ vạch. Còn $2$ bước nữa mới về $1$, nên người gọi nhận một bước: $9\cdot8=72\equiv7$. Và $7^2=49=3\cdot13+10$.
:::

## Ghi chú lịch sử

**Một cách làm cũ và một cách làm mới.** Phương pháp trong câu chuyện này mang hai cái tên. Alberto Tonelli tìm ra cách làm trước. Daniel Shanks, sống từ 1917 đến 1996, sửa lại để thừa số sai lệch được mang theo và chỉnh dần. Ezra Brown kể chuyện này trong một bài báo có nhan đề gồm toàn các con số. Cái mà ta gọi là thừa số sai lệch, ông gọi là "fudge factor", tức là một số người ta thêm vào để phép tính ra vừa khít. Ông cũng kể rằng theo cách đếm của Shanks, trong hai phần ba các trường hợp, lần thử đầu tiên đã đúng rồi.

*Nguồn: Ezra Brown, "Square Roots from 1; 24, 51, 10 to Dan Shanks", College Mathematics Journal 30, 1999.*

**Một căn bậc hai trong chữ ký.** Nhiều máy tính ký các thông điệp bằng một phương pháp tên là Ed25519. Để tiết kiệm chỗ, người ta chỉ gửi một tọa độ của một điểm kèm thêm một bit, và người nhận phải tự tìm tọa độ kia. Đó là một căn bậc hai modulo một số nguyên tố chia cho $8$ dư $5$. Quy tắc năm 2017 viết: tính một lũy thừa làm số thử. Nếu bình phương của số thử đúng thì lấy số ấy. Nếu bình phương thừa ra một thừa số $-1$ thì nhân thêm với $2^{(p-1)/4}$. Ngoài ra thì không có căn, và thông điệp bị từ chối. Trường hợp thứ ba chính là một cánh cổng đóng.

*Nguồn: Simon Josefsson và Ilari Liusvaara, "Edwards-Curve Digital Signature Algorithm (EdDSA)", RFC 8032, 2017.*
