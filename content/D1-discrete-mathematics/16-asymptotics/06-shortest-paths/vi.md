---
title: Đường ngắn nhất tới từng đảo
form: 2
quote: "Súp của tôi có mặt trên cả sáu đảo khi chưa chiếc thuyền nào rời bến."
by: "Đầu bếp của cảng, tay ôm cái nồi không"
---

Sáu hòn đảo đặt súp, và đã đặt súp thì phải nóng. Sáu người chèo thuyền đứng sẵn, mỗi người một nồi, tất cả sẽ rời cảng cùng một lúc. Mỗi người cần một đường riêng, đường ngắn nhất tới đảo của mình, vì cứ mỗi phút súp lại nguội đi một chút, mà súp thì không cần biết lỗi tại ai.

Trên bàn bác hoa tiêu có tấm hải đồ khắc trên gỗ. Mỗi lối nước là một cái rãnh, và cạnh mỗi rãnh có ghi số phút.

| Lối nước | Số phút | Lối nước | Số phút |
|---|---:|---|---:|
| cảng đến A | 7 | C đến D | 3 |
| cảng đến B | 3 | C đến E | 5 |
| cảng đến D | 14 | D đến E | 4 |
| A đến B | 2 | D đến F | 6 |
| A đến C | 4 | E đến F | 2 |
| B đến C | 5 | | |

![Hình 1. Cảng H, sáu hòn đảo và các lối nước. Chỉ các đường nối và số phút là đáng kể, còn hình vẽ thế nào cũng được.](figs/01-vi.svg)

"Muốn đến A thì đi lối đến A," Oliver bảo. Nghe thì khó mà cãi, nhưng lại sai. Lối thẳng đến A mất 7 phút, còn đi qua B thì chỉ $3+2=5$. Ở Chương 10, đường ngắn nhất là đường qua ít cầu nhất, và chỉ cần đi từ chỗ xuất phát ra ngoài, mỗi lần thêm một cầu. Hễ các lối có độ dài thì một đường nhiều chặng có thể ngắn hơn.

Cũng có thể thử hết mọi đường. Nhưng đến bây giờ thì ta đã biết những công việc phải thử hết mọi thứ rồi sẽ ra sao.

## Súp chảy

Oliver muốn cầm cái muôi chỉ cho mọi người thấy ý mình, và cái nồi to nhất đổ kềnh. Súp tràn qua mép bàn, chảy lên tấm hải đồ, rơi vào cái lỗ là cảng, rồi từ đó chảy ra cả ba rãnh cùng một lúc.

Không ai lau cả, vì Alice đã kêu lên "Để yên đấy!" và rút đồng hồ ra. Rãnh nào súp cũng chảy nhanh như nhau, mỗi giây đi được một phút trên hải đồ. Sau 3 giây, súp đến B. Tất nhiên súp không dừng ở đó mà chảy tiếp vào các rãnh đi từ B. Sau 5 giây, súp đến A, và đến từ phía B, trong khi súp ở cái rãnh dài đi thẳng từ cảng vẫn còn đang trên đường.

![Hình 2. Súp sau 5 giây. Súp đã đến B và A, còn trong ba rãnh thì vẫn đang chảy.](figs/02-vi.svg)

Đảo nào cũng ướt lần đầu khi súp đến theo đường ngắn nhất, vì súp đi mọi đường cùng một lúc. Vậy chỉ cần một bảng ghi lúc nào thì đảo nào ướt. Có lập được bảng ấy mà không cần súp không?

## Đảo gần nhất còn mở

Được chứ, và chỉ cần nghĩ đến những lúc có chuyện xảy ra. Alice treo một tấm bảng, mỗi đảo có một số: thời gian tốt nhất biết được *cho đến lúc này*. Một đảo là **đã chốt** khi số của nó là số cuối cùng, còn không thì đảo ấy vẫn mở. Mỗi vòng, cô bé làm hai việc.

1. Lấy đảo mở có số nhỏ nhất và chốt lại.
2. Xem mọi lối từ đảo ấy đến các đảo còn mở. Nếu đi lối này nhanh hơn số trên bảng thì ghi số mới, và ghi bên cạnh là đi từ đảo nào tới.

| Vòng | Chốt | A | B | C | D | E | F |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | cảng, 0 | 7 | 3 | ? | 14 | ? | ? |
| 2 | B, 3 | 5 | | 8 | 14 | ? | ? |
| 3 | A, 5 | | | 8 | 14 | ? | ? |
| 4 | C, 8 | | | | 11 | 13 | ? |
| 5 | D, 11 | | | | | 13 | 17 |
| 6 | E, 13 | | | | | | 15 |
| 7 | F, 15 | | | | | | |

Ở vòng hai, số 7 của A thành $3+2=5$. Ở vòng ba, từ A cũng đến được C trong $5+4=9$ phút, nhưng trên bảng đã có số 8, nên giữ nguyên. Số của D lúc đầu là 14, theo lối đi thẳng, rồi giảm xuống $8+3=11$. F thì được 17 trước, rồi mới được 15.

![Hình 3. Bốn trong bảy vòng. Đảo đã chốt được tô đặc, đường đậm cho biết đi từ đâu tới.](figs/03-vi.svg)

Từ F, lần ngược theo các ghi chú thì gặp E, C, B rồi đến cảng. Đó là đường cho người chèo thuyền thứ sáu, 15 phút, qua ba hòn đảo. Cách làm này gọi là **thuật toán Dijkstra**.

## Vì sao số ấy là số cuối cùng

"Biết đâu còn đường khác đến B ngắn hơn," Oliver nói sau vòng một. "Ta đã xem hết hải đồ đâu."

Đây chính là chỗ cốt yếu. Trong mười một lối, Alice mới xem ba, thế mà đã bảo số 3 ở B là số cuối cùng. Làm sao cô bé biết được?

Hãy lấy bất cứ đường nào khác từ cảng đến B. Đường ấy phải rời cảng. Nếu đến A trước thì đã mất 7 phút khi chưa đi đâu tiếp, còn nếu đến D trước thì mất hẳn 14. Phần đường còn lại có thể ngắn, nhưng không thể trả lại phút nào. Vậy đường nào khác cũng mất ít nhất 7 phút, và số 3 của B là số cuối cùng.

Ở những vòng sau cũng thế. Lúc bắt đầu vòng bốn, cảng, B và A đã chốt, trên bảng có C với số 8 và D với số 14. Hãy lấy bất cứ đường nào đến C, dù khôn khéo đến đâu. Đường ấy bắt đầu giữa những nơi đã chốt và kết thúc ở một nơi còn mở, nên phải có lúc nó gặp một đảo mở *lần đầu tiên*. Cho đến lúc ấy, nó chỉ đi qua những đảo đã chốt, và với những đường như thế thì bảng đã có số tốt nhất. Nếu đảo mở đầu tiên ấy là C thì đường này mất ít nhất 8 phút. Nếu là D thì đã mất 14 phút rồi, mà từ D đi tiếp thì còn tốn thêm, may lắm là không tốn gì. Không có đường nào đến C dưới 8 phút.

![Hình 4. Mọi đường khác đến C đều vượt ranh giới ở một đảo mở đầu tiên. Số ở đó không nhỏ hơn số ở C.](figs/04-vi.svg)

Lý do ấy không cần đến mấy con số này. Đảo mở đầu tiên trên đường có số ít nhất bằng số của đảo ta chốt, vì ta chọn số nhỏ nhất. Và phần đường sau đó không có độ dài âm.

Có một điều đã được dùng ở đây: với những đường chỉ đi qua đảo đã chốt, bảng quả thật có số tốt nhất. Lúc đầu thì đúng như vậy, và vòng nào cũng giữ được điều ấy, vì ta xem mọi lối đi từ đảo vừa chốt. Liệu một đường có thể qua đảo vừa chốt, rồi quay lại một đảo chốt trước đó, rồi mới đi ra không? Làm thế chẳng lợi gì, vì đảo kia đã chốt từ trước với một số không lớn hơn.

::: {.verse}
**Lối khác**

| Muốn đi lối khác thì đi,
| Gặp hòn đảo mở là khi đã xa.
| Chẳng gần hơn đảo chọn ra,
| Đường còn lại, dẫu chỉ là một gang,
| Vẫn là đi tới, chẳng mang
| Phút nào trả lại cho chàng lái đâu.
:::

## Người lái đò trả tiền cho khách

Lý do trên sẽ hỏng ở chỗ nào? Ở chỗ phần đường còn lại trả lại một cái gì đó. Phút thì không trả lại được, nhưng tiền thì có thể. Đi đến A mất 2 xu, đến B mất 3 xu. Còn từ B đến A có một ông lái đò già, buồn vì vắng người đến nỗi ai đi cũng được ông cho 2 xu, nhưng chỉ theo chiều ấy thôi.

![Hình 5. Những lối tính bằng xu. Mũi tên từ B đến A trả cho bạn 2 xu.](figs/05-vi.svg)

Cách làm trên lấy số nhỏ hơn và chốt A với số 2. Thế là sai, vì đi qua B chỉ tốn $3-2=1$. Đảo mở đầu tiên trên đường này là B, và đến đó thì đã tốn hơn 2, nhưng sau đó lại có một chặng có độ dài nhỏ hơn 0. Với những lối như thế thì có những cách khác, và chúng tốn nhiều công hơn. Nếu ông lái đò trả tiền theo cả hai chiều thì thậm chí không có đường nào rẻ nhất, vì Oliver sẽ đi qua đi lại cho đến khi ông cụ không còn xu nào.

## Khác với bản đồ dây cáp

Ở Chương 11, các đảo được nối với nhau bằng mạng dây cáp rẻ nhất. Nếu từ mười một lối này chọn ra một mạng nối hết mọi nơi, có tổng số phút nhỏ nhất, thì được các lối 2, 2, 3, 3, 4 và 4, cộng lại là 18. Sao không gửi súp theo dây cáp luôn?

| Đảo | A | B | C | D | E | F |
|---|---:|---:|---:|---:|---:|---:|
| Đường ngắn nhất | 5 | 3 | 8 | 11 | 13 | 15 |
| Đi theo dây cáp | 5 | 3 | 9 | 12 | 16 | 18 |

Các lối đã chốt cũng làm thành một mạng không có vòng khép kín, tức là một cây. Tổng của cây này là 20, nên nếu làm mạng dây cáp thì đắt quá. Nhưng với riêng từng đảo thì nó cho đường ngắn nhất, còn cây kia thì không. Hai câu hỏi, hai cái cây.

![Hình 6. Bên trái là các lối của súp, bên phải là mạng rẻ nhất. Chúng có chung bốn lối.](figs/06-vi.svg)

## Mất bao lâu

Giả sử có $n$ nơi và $m$ lối. Mỗi vòng ta tìm số nhỏ nhất còn mở, nhiều nhất $n$ lần nhìn, và có $n$ vòng. Mỗi lối được xem không quá hai lần, từ mỗi đầu một lần. Tổng cộng là $O(n^2)$, vì có nhiều nhất $\frac{n(n-1)}2$ lối.

Với bản đồ đường bộ có một triệu thị trấn thì đó là $10^{12}$ bước, phần lớn chỉ để tìm số nhỏ nhất. Vì thế người ta cất những số còn mở trong một **đống**, tiếng Anh là heap. Đó là một cây mà mỗi chỗ có nhiều nhất hai chỗ ngay dưới, và không số nào lớn hơn các số nằm dưới nó. Vậy số nhỏ nhất nằm trên cùng. Lấy số ấy ra hay thêm một số mới vào thì chỉ phải sửa lại một đường từ trên xuống dưới, và trong đống có một triệu số thì đường ấy dài khoảng 20 bước. Công việc trở thành $O((n+m)\log n)$. Với ba triệu con đường, đó là khoảng $4\,000\,000\cdot20=80\,000\,000$ bước, thay vì một triệu triệu.

## Con đường đã đi

![Hình 7. Từ nồi súp bị đổ đến hai cái cây.](figs/07-vi.svg)

::: {.verse}
**Hai cái cây**

| Người kéo cáp tính tổng,
| Tổng càng ít càng hay.
| Người nấu súp chỉ muốn
| Nồi nào cũng tới ngay.
|
| Cùng một tấm hải đồ,
| Hai câu hỏi, hai cây.
| Bốn lối nước chung nhau,
| Còn hai lối chia tay.
:::

Chỗ súp còn lại vẫn đủ cho sáu nồi, và mười lăm phút sau khi thuyền rời cảng, nồi cuối cùng đã nằm trên bàn ở đảo F, hãy còn nóng. Buổi tối, bác hoa tiêu tự mình ra khơi. Bác không đến một đảo nào riêng. Bác phải đến tất cả, mỗi đảo đúng một lần, rồi về nhà trước khi trời tối. Trên bảng đã có bao nhiêu đường ngắn nhất như thế, việc này liệu có gì khó?

## Bí mật toán học

> Trong một đồ thị mà các cạnh có độ dài không âm, **khoảng cách** từ chỗ xuất phát đến một nơi là độ dài của đường ngắn nhất đến đó.
>
> **Thuật toán Dijkstra:** chỗ xuất phát có số 0. Mỗi vòng
>
> 1. chốt nơi còn mở $u$ có số $D(u)$ nhỏ nhất,
> 2. với mỗi cạnh dài $w$ từ $u$ đến một nơi còn mở $v$: nếu $D(u)+w<D(v)$ thì $D(v)$ trở thành $D(u)+w$, và ghi lại rằng đi từ $u$ tới.
>
> **Vì sao đúng:** mọi đường khác đến $u$ đều có một nơi còn mở đầu tiên $y$. Đến đó, đường ấy đã dài ít nhất $D(y)\ge D(u)$, và phần còn lại không âm.
>
> Các ghi chú làm thành một **cây các đường ngắn nhất**. Nói chung, cây này khác mạng rẻ nhất.
>
> Với $n$ nơi và $m$ cạnh, $O(n^2)$ bước là đủ, còn nếu dùng đống thì $O((n+m)\log n)$.

Cách đọc các ký hiệu: $D(v)$ là số ghi trên bảng ở nơi $v$, và cuối cùng thì số đó là khoảng cách. Trong bảng, dấu ? nghĩa là chưa biết đường nào. Nơi nào không bao giờ có số thì từ chỗ xuất phát không đến được.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Khoảng cách khi có độ dài | Súp chảy trong rãnh | Nhiều chặng hơn vẫn có thể ngắn hơn |
| Chốt đảo gần nhất | Tấm bảng, mỗi đảo một số | Tìm mọi khoảng cách trong một lượt |
| Đảo mở đầu tiên | Ranh giới trên hải đồ | Chứng minh một số là số cuối cùng |
| Độ dài âm | Ông lái đò trả tiền cho khách | Biết khi nào cách làm hỏng |
| Đống | Số nhỏ nhất nằm trên cùng | Cho bản đồ có hàng triệu nơi |

## Thử nghĩ xem

1. Nhờ một con kênh mới, từ B đến C chỉ còn 1 phút. Những số nào thay đổi, và các đảo được chốt theo thứ tự nào?
2. Lối nào cũng mất 1 phút. Cách làm này chốt các đảo theo thứ tự nào, và điều đó làm bạn nhớ đến gì?
3. Lối nào cũng dài thêm 2 phút, vì người chèo phải nghỉ một lần. Các đường ngắn nhất có giữ nguyên không? Hãy thử với A.

::: {.answers}
**Lời giải.** 1. B 3, C 4, A 5, D 7, E 9, F 11. Trừ A và B, số nào cũng thay đổi, và bây giờ C được chốt trước A. 2. Trước hết là A, B và D với số 1, rồi C, E và F với số 2, những số bằng nhau thì theo thứ tự nào cũng được. Đó là cách tìm ở Chương 10, đi ra ngoài mỗi lần thêm một cầu. 3. Không. Đến A thì đi thẳng mất 9 phút, qua B mất $5+4=9$ phút, vậy bây giờ hai đường tốt như nhau. Nếu mỗi lối thêm 3 phút thì đường thẳng thắng. Đường nào nhiều chặng thì thiệt hơn.
:::

## Ghi chú lịch sử

**Một chương trình cho những người không làm tính.** Năm 1956, người ta phải cho công chúng xem một chiếc máy tính mới, và Edsger Dijkstra tìm một bài toán mà ai cũng hiểu. Ông lấy bản đồ đường bộ Hà Lan đã rút gọn đi một chút, rồi cho máy tìm đường ngắn nhất giữa hai thành phố. Ông chọn 64 thành phố để 6 bit là đủ ghi số hiệu của một thành phố, vì $2^6=64$. Cách làm được in năm 1959, trong một bài báo dài hai trang, cùng với một cách tìm mạng rẻ nhất.

*Nguồn: MacTutor History of Mathematics, tiểu sử Edsger Wybe Dijkstra.*

**Vẫn còn điều mới.** Tháng 4 năm 2025, 66 năm sau bài báo ấy, Ran Duan và bốn người khác công bố một cách làm nhanh hơn thuật toán Dijkstra trên những bản đồ có ít đường. Cách này cần $O(m\log^{2/3}n)$ bước cho $m$ con đường một chiều, và ở đây cũng không độ dài nào được âm. Họ viết rằng đó là kết quả đầu tiên thuộc loại này.

*Nguồn: R. Duan, J. Mao, X. Mao, X. Shu, L. Yin, Breaking the Sorting Barrier for Directed Single-Source Shortest Paths, arXiv 2504.17033, 2025.*
