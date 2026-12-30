---
title: Vẫn luật ấy, một lối khác
form: 2
quote: "Củi không cần biết ai đúng ai sai. Thế nên tôi thích nói chuyện với củi."
by: "Bà Quennadom, lúc bổ củi"
---

Bà Quennadom buộc củi thành từng bó ba que, que nào không buộc được thì cho vào lò trước. Alice và Oliver mang đến cho bà một hợp âm. Đó là hợp âm của $5$:

$$g=\zeta-\zeta^2-\zeta^3+\zeta^4.$$

Ở đây $\zeta$ là mũi tên dài $1$ xoay đi một phần năm vòng, hai số chính phương $1$ và $4$ mang dấu cộng, hai số còn lại mang dấu trừ. Hôm qua, ở trong hang, hai bạn đã nhân $g$ với chính nó và được $g^2=5$. Bây giờ họ muốn tính $g^3$ để nghe xem số ba có gì muốn nói.

Alice chỉ cần một dòng: $g^3=g^2\cdot g=5g$. Oliver thì chưa kịp nghĩ đã làm. Cậu viết ra ba dấu ngoặc rồi bắt đầu nhân. Từ mỗi ngoặc lấy một số hạng, thế là phải có $4\cdot4\cdot4=64$ tích. Mặt bàn không đủ chỗ. Nhưng bà Quennadom có củi.

Oliver bèn chặt que, mỗi tích một que, trên mỗi que khắc ba con số. Số thứ nhất cho biết lấy số hạng nào ở ngoặc đầu, $1$, $2$, $3$ hay $4$, hai số sau cũng thế với ngoặc thứ hai và thứ ba. Lúc Alice cầm một dòng của mình đi vào, sáu mươi tư que củi đã nằm la liệt trên sàn bếp.

Kết quả đã biết rồi thì cả buổi chiều ấy có phải là công cốc không?

![Hình 1. Bếp của bà Quennadom. Hai mươi bó ba que đã buộc xong, còn thừa bốn que, một que bà đang cầm.](figs/01-vi.svg)

## Bó ba que

Bà Quennadom không nhìn hợp âm, bà nhìn đống que. Bà nhặt một que khắc $1,1,2$. Đưa số cuối lên đầu thì thành $2,1,1$, bà bèn tìm que ấy. Đưa số cuối lên đầu lần nữa thì thành $1,2,1$. Bà tìm được cả que này, và buộc ba que lại. Ba tích này bằng nhau, vì nhân theo thứ tự nào cũng thế. Sáu mươi que đều làm được như vậy, thành hai mươi bó.

Có bốn que không buộc được. Ba số khắc trên mỗi que ấy giống hệt nhau: $1,1,1$ rồi $2,2,2$ rồi $3,3,3$ rồi $4,4,4$. Đưa số cuối lên đầu bao nhiêu lần thì vẫn là que ấy, mà mỗi loại chỉ có một que. Bà Quennadom liền mở cửa lò.

::: {.verse}
**Cho gì vào lò**

| Bà đem buộc củi bó ba,
|   hai mươi bó gọn xếp ra góc nhà.
| Còn thừa bốn chiếc thôi mà,
|   bà toan nhóm bếp đun trà cho xong.
| Vội vàng Alice can: "Không!
|   Hai mươi bó ấy, bỏ trong lò này.
| Bốn que chẳng buộc được đây
|   mới là câu đáp cả ngày ta mong."
:::

Bốn que ấy có gì mà quý? Mỗi que là tích của ba số hạng giống nhau. Số hạng mang dấu trừ thì tích vẫn mang dấu trừ, vì trừ nhân trừ nhân trừ là trừ. Bốn que cộng lại là

$$\zeta^3-\zeta^6-\zeta^9+\zeta^{12}.$$

Hai bạn nhận ra ngay hợp âm này. Mỗi giọng $a$ đang hát bè của $3a$, và hôm qua ta đã thấy khi đó xảy ra chuyện gì. Nếu $3$ là số chính phương trên mặt đồng hồ năm vạch thì hợp âm giữ nguyên, nếu không thì hợp âm đổi ngược. Số $3$ không phải là số chính phương ở đó, nên bốn que củi cộng lại bằng $-g$.

![Hình 2. Cứ đưa số cuối lên đầu, ta được ba que của cùng một bó. Que có các số giống nhau thì đứng một mình.](figs/02-vi.svg)

## Một thứ, hai cách tính

Bây giờ có hai cách tính $g^3$, và hai kết quả phải bằng nhau. Cách ngắn là của Alice: $g^3=5g$. Cách dài lấy từ sàn bếp. Mỗi bó bằng ba lần một mũi tên, mang dấu cộng hoặc trừ. Vậy tất cả các bó cộng lại là $3X$, trong đó $X$ là tổng của hai mươi mũi tên có dấu, và

$$5g=-g+3X.$$

Trong $X$ có những mũi tên nào, ta không cần biết. Để bỏ được $g$, ta nhân tất cả với $g$ thêm một lần. Vì $g^2=5$ nên ta được

$$5\cdot5=-5+3Y,\quad\text{hay}\quad5\cdot(5+1)=3Y,$$

với $Y$ cũng ghép từ các mũi tên. Vế phải chia hết cho $3$, nên $5\cdot(5+1)$ chia hết cho $3$. Mà $5$ thì không, vậy $5+1$ phải chia hết cho $3$.

Dĩ nhiên ai chẳng biết $6$ chia hết cho $3$. Nhưng hãy xem số $+1$ ấy ở đâu ra. Nó chính là dấu trừ của $-g$, mà dấu trừ này nói rằng $3$ không phải là số chính phương trên mặt năm vạch. Nếu là dấu cộng thì ta phải có $5\cdot(5-1)=20$, mà $20$ không chia hết cho $3$. Vậy dấu của $3$ trên mặt $5$ vạch quyết định $5$ dừng ở đâu trên mặt ba vạch: ở $-1$, tức là ở $2$, hay ở $1$. Trên mặt ấy chỉ có $1$ là số chính phương. Cho nên $5$ không phải là số chính phương trên mặt $3$ vạch.

Điều đã biết là mặt $5$ vạch trả lời ra sao về số $3$. Điều mới biết là mặt $3$ vạch trả lời ra sao về số $5$. Que củi cho câu thứ nhất, cách tính ngắn cho câu thứ hai. Cả hai cùng tính một số $g^3$, nên hai câu trả lời phải khớp nhau. Buổi chiều của Oliver không phải là công cốc.

![Hình 3. Lũy thừa bậc ba của hợp âm, tính theo hai cách.](figs/03-vi.svg)

## Bảy con số trên que

Bây giờ lấy hợp âm của $3$ và lũy thừa bậc $7$. Hợp âm này chỉ có hai mũi tên, $g=\zeta-\zeta^2$, và ở đây $\zeta$ xoay một phần ba vòng. Từ hôm ở trong hang ta biết $g^2=-3$.

- **Cách tính ngắn.** $g^7=(g^2)^3\cdot g=(-3)^3g=-27g$. Trên mặt bảy vạch, $-27$ dừng ở $1$, vì $-27=1-28$. Tiêu chuẩn Euler cho biết điều này có nghĩa gì: trên mặt ấy, lũy thừa bậc $3$ của một số dừng ở $1$ nếu số đó là số chính phương, dừng ở $-1$ nếu không phải. Vậy $-3$ là số chính phương trên mặt $7$ vạch. Đúng thế, vì nó dừng ở $4$.
- **Que củi.** Có $2^7=128$ que khắc bảy con số. Hai que dôi ra là $1,1,1,1,1,1,1$ và $2,2,2,2,2,2,2$. Còn lại $126$ que làm thành $18$ bó bảy que. Hai que dôi ra bằng $\zeta^7-\zeta^{14}$. Ở đây cứ ba bước là trọn một vòng, nên đó là $\zeta-\zeta^2$, chính là hợp âm ban đầu. Vậy $7$ là số chính phương trên mặt $3$ vạch.
- **So sánh.** $-27g=g+7X$. Hai dấu cùng là dấu cộng, và phần còn lại, $-28g$, là bảy lần một thứ gì đó.

## Với hai số nguyên tố bất kỳ

Cho $p$ và $q$ là hai số nguyên tố lẻ khác nhau, và $g$ là tổng Gauss của $p$. Ta biết $g^2$ bằng $p$ nếu $p$ chia cho $4$ dư $1$, bằng $-p$ nếu dư $3$. Số $p$ kèm theo dấu ấy viết là $p^*$, đọc là "p sao". Chẳng hạn $5^*=5$ và $7^*=-7$. Ký hiệu $\left(\frac ap\right)$ là dấu của $a$ trên mặt đồng hồ $p$ vạch, không phải là phân số. Ta nâng $g$ lên lũy thừa bậc $q$.

- **Cách tính ngắn.** Số $q-1$ chẵn, nên $g^q=g\cdot(g^2)^{\frac{q-1}2}=(p^*)^{\frac{q-1}2}g$. Theo tiêu chuẩn Euler, trên mặt $q$ vạch lũy thừa này dừng ở dấu $\left(\frac{p^*}q\right)$. Vậy nó bằng dấu ấy cộng với một bội của $q$, cũng như $-27$ bằng $1-28$.
- **Que củi.** Mỗi que khắc $q$ con số. Cứ đưa số cuối lên đầu, ta được các que của cùng một bó $q$ que, chỉ dôi ra những que có mọi số giống nhau. Chúng tạo thành hợp âm trong đó $a$ hát bè của $qa$, tức là $\left(\frac qp\right)g$. Các bó thì bằng $q$ lần một tổng các mũi tên.
- **So sánh.** Như vậy $\left(\frac{p^*}q\right)g$ và $\left(\frac qp\right)g$ hơn kém nhau $q$ lần một tổng các mũi tên. Nhân với $g$. Khi đó số $\left(\left(\frac{p^*}q\right)-\left(\frac qp\right)\right)p^*$ cũng bằng $q$ lần một tổng các mũi tên.

Trong ngoặc là hiệu của hai dấu, nên nó bằng $0$, $2$ hoặc $-2$. Giả sử nó bằng $2$ hay $-2$. Khi đó $2p$ chia hết cho $q$. Nhưng $q$ là số nguyên tố lẻ khác $p$, nên không thể như vậy. Vậy trong ngoặc là $0$, và hai dấu bằng nhau:

$$\left(\frac{p^*}q\right)=\left(\frac qp\right).$$

Đến đây giáo sư Abel hắng giọng. Ta mới biết $2p$ bằng $q$ lần một tổng các mũi tên. Thế đã chắc nó bằng $q$ lần một số nguyên chưa? Chắc, ông nói, nhưng điều ấy phải chứng minh, và ta tạm tin lời ông. Riêng với $3$ và $5$ thì ta tự kiểm tra được: từ $30=3Y$ suy ra $Y=10$.

## Ngoại lệ đi đâu mất

Luật này không có ngoại lệ, mà luật cũ thì có một. Ngoại lệ ấy đi đâu rồi? Hỏi mặt đồng hồ $11$ vạch về số $7$, nó bảo không. Hỏi nó về $7^*=-7$, số này dừng ở $4$. Nó bảo có, vì $4$ là số chính phương ở đó, và mặt đồng hồ $7$ vạch cũng bảo có khi được hỏi về $11$.

| $q$ | $7$ có là số chính phương trên mặt $q$ vạch? | $-7$ có là số chính phương trên mặt $q$ vạch? | $q$ có là số chính phương trên mặt $7$ vạch? |
|:---:|:---:|:---:|:---:|
| 3 | có | không | không |
| 5 | không | không | không |
| 11 | không | có | có |
| 13 | không | không | không |

Hai cột cuối giống nhau ở mọi hàng. Cột thứ hai khác chúng ở $3$ và $11$, tức là ở những số nguyên tố chia cho $4$ dư $3$, vì trên các mặt đồng hồ ấy $-1$ không phải là số chính phương và dấu trừ làm đổi câu trả lời. Vậy hai luật nói cùng một điều, còn ngoại lệ thì nằm cả trong dấu sao.

![Hình 4. Mặt đồng hồ mười một vạch. Tấm gương đưa 7 sang số đối là 4, và 4 là số chính phương.](figs/04-vi.svg)

## Bó chỉ có hai que

Bà Quennadom muốn biết có buộc bốn que một được không. Bà chặt một que khắc $1,2,1,2$. Đưa số cuối lên đầu một lần thì được $2,1,2,1$, hai lần thì lại thành que cũ. Bó này chỉ có hai que, không buộc chung với các bó kia được.

Với năm con số thì không có chuyện ấy. Giả sử một que trở lại như cũ sau hai lần. Khi đó số thứ nhất bằng số thứ ba, số thứ ba bằng số thứ năm, số thứ năm bằng số thứ hai, số thứ hai bằng số thứ tư. Cả năm số bằng nhau, vậy đó là một que dôi ra. Với mọi số nguyên tố $q$ và mọi số lần $d$ từ $1$ đến $q-1$ cũng thế, vì trên mặt đồng hồ $q$ vạch, bước dài $d$ đi tới mọi chỗ. Với bốn vạch thì bước dài $2$ chỉ đi tới một nửa.

![Hình 5. Que bốn số có thể trở lại như cũ sau hai lần đưa số cuối lên đầu. Với năm số, bước dài hai đi tới mọi chỗ.](figs/05-vi.svg)

## Chứng minh hai lần để làm gì

Thửa ruộng của ông Pirrakarr đã đủ rồi. Hôm nay luật ấy đâu có đúng hơn hôm kia.

| | Thửa ruộng | Hợp âm |
|:---|:---|:---|
| Đếm cái gì | Cây ở hai bên sợi dây | Que củi theo bó $q$ que |
| Vì sao hai mặt đồng hồ gặp nhau | Chung một thửa ruộng | Hai cách tính của cùng một $g^q$ |
| Ngoại lệ | Số cây là số lẻ | Dấu trừ trong $p^*$ |
| Cần có gì | Một cây bút chì | Các mũi tên, và một điều tạm tin |

Chỗ khác nhau lộ ra khi ta hỏi một điều mới. Trên một mặt đồng hồ, những số nào là lập phương, và chúng có luật gì không? Thửa ruộng không trả lời được, vì nó chỉ biết chẵn với lẻ. Còn hợp âm thì có thể hát với ba loại dấu thay vì hai, và quả thật nó dẫn tới một luật như thế. Đó là một lý do khiến Gauss cứ đi tìm thêm chứng minh cho một định lý ông đã chứng minh xong.

## Con đường đã đi

![Hình 6. Con đường đã đi.](figs/06-vi.svg)

::: {.verse}
**Hai chứng minh**

| Một lối ra ngoài đồng,
|   trồng cây và căng dây.
| Một lối ngồi bên bếp,
|   hát và buộc củi đầy.
|
| Hai lối chẳng gặp nhau
|   mà cùng về một ngõ.
| Trên thềm, dấu giày ai
|   vừa mới in còn đó.
:::

Tối đến, hai mươi bó củi cháy trong lò, còn bốn que kia nằm trên kệ cạnh mấy quả mộc qua. Bà Quennadom nhờ hai bạn gửi lời hỏi thăm sang đồi đông, bảo là chẳng gửi riêng ai.

Bó hai que vẫn nằm trên sàn. Luật này không nói gì về mặt đồng hồ bốn vạch hay mười lăm vạch. Nhưng người ta vẫn hỏi. Nếu ai đó muốn biết thật nhanh $2$ có phải là số chính phương trên mặt đồng hồ $15$ vạch hay không, thì có được cứ dùng luật rồi cầu may không?

## Bí mật toán học

> **Số kèm dấu của nó:** với số nguyên tố lẻ $p$, đặt $p^*=\left(\frac{-1}p\right)p$, tức là $p$ nếu $p$ chia cho $4$ dư $1$, và $-p$ nếu dư $3$. Tổng Gauss $g$ của $p$ có $g^2=p^*$.
>
> **Hai cách tính một lũy thừa:** cho $q$ là số nguyên tố lẻ khác $p$. Khi đó, sai khác $q$ lần một tổng các mũi tên $\zeta^a$ với hệ số nguyên,
> $$\begin{gathered}g^q=(p^*)^{\frac{q-1}2}g\equiv\left(\frac{p^*}q\right)g,\\ g^q\equiv\sum_{a=1}^{p-1}\left(\frac ap\right)\zeta^{aq}=\left(\frac qp\right)g.\end{gathered}$$
>
> **Luật tương hỗ bậc hai, dạng ngắn:**
> $$\left(\frac{p^*}q\right)=\left(\frac qp\right).$$

Ở đây dấu $\equiv$ nghĩa là hai vế chỉ hơn kém nhau $q$ lần một tổng như thế. Ký hiệu $\left(\frac ap\right)$ bằng $1$ nếu $a$ là số chính phương trên mặt đồng hồ $p$ vạch, bằng $-1$ nếu không phải, và không bao giờ là phân số.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Lũy thừa thành que củi | Mỗi dấu ngoặc một con số trên que | Bày ra mọi tích của $g^q$ |
| Bó $q$ que | Đưa số cuối lên đầu | Bỏ được mọi tích, chỉ chừa $p-1$ tích |
| Que dôi ra | Bốn que trước cửa lò | Chúng bằng $\left(\frac qp\right)g$ |
| Hai cách tính | $5g=-g+3X$ | Nối mặt đồng hồ $p$ vạch với mặt $q$ vạch |
| $p^*$ | $-7$ thay cho $7$ | Luật không còn ngoại lệ |
| $q$ nguyên tố | Que $1,2,1,2$ chỉ thành bó hai | Thiếu điều này thì bó không đủ que |

## Thử nghĩ xem

1. Hợp âm của $3$ là $g=\zeta-\zeta^2$. Oliver nâng nó lên lũy thừa bậc $5$. Có bao nhiêu que, bao nhiêu bó năm que, và bao nhiêu que dôi ra?
2. Vẫn với $p=3$ và $q=5$. $3^*$ bằng bao nhiêu, và $(3^*)^2$ đứng ở đâu trên mặt đồng hồ năm vạch? Điều đó nói gì về số $5$ trên mặt đồng hồ ba vạch?
3. Viết ra $13^*$, $19^*$ và $29^*$. Với số nguyên tố nào thì không cần đến dấu sao?

::: {.answers}
**Lời giải.** 1. Có $2^5=32$ que. Hai que dôi ra là $1,1,1,1,1$ và $2,2,2,2,2$, còn $30$ que kia làm thành sáu bó. 2. $3^*=-3$, và $(-3)^2=9$ đứng ở $4$, tức là ở $-1$. Vậy cách tính ngắn cho dấu $-1$, và cách tính bằng que củi cũng phải cho dấu ấy. Số $5$ không phải là số chính phương trên mặt đồng hồ ba vạch. Nhìn mặt đồng hồ thì đúng thế, vì $5$ đứng ở $2$. 3. $13^*=13$, $19^*=-19$, $29^*=29$. Với $13$ và $29$, dấu sao không làm thay đổi gì. Hai số này chia cho $4$ dư $1$.
:::

## Ghi chú lịch sử

**Một chứng minh kẹp trong sách.** Gotthold Eisenstein, người đã cho ta thửa ruộng với sợi dây, mất tháng 10 năm 1852, lúc hai mươi chín tuổi. Một tháng sau, cha mẹ ông viết thư cho Gauss. Họ gửi kèm cuốn sách về số học của Gauss mà con trai họ từng dùng, cuốn sách mà theo lời họ, anh chỉ gọi bằng một cái tên là "Gauss của con". Trong sách đầy những ghi chép và những tờ giấy kẹp thêm. Trên một tờ có một chứng minh của luật tương hỗ chưa từng in, đề ngày 26 tháng 1 năm 1845. Nó không dùng cây cũng chẳng dùng que củi, mà dùng một hàm tên là tang. Lúc ông viết tờ giấy ấy, chứng minh với sợi dây đã in rồi.

*Nguồn: F. Lemmermeyer, "Ein Brief von Eisensteins Eltern an Gauss", arXiv 2101.04519, 2021.*
