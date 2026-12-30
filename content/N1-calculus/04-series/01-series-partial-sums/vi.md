---
title: Một nửa, rồi một nửa của một nửa
form: 2
quote: "Cả đời đi đường, chưa bao giờ bọn mình gần tới nơi đến thế."
by: "Chiếc ủng bên trái của bác Lummane, tối thứ chín"
---

Bác Lummane chưa lần nào đi tới nơi mình định tới, vậy mà dọc sông Dài không có khách bộ hành nào thảnh thơi hơn. Bác gầy, kiên nhẫn, mặc áo khoác xám, đi đôi ủng đã vá không biết bao nhiêu lần, và chỉ giữ đúng một lệ: mỗi ngày đi một nửa quãng đường còn lại. Chiều đến, đi hết nửa ấy là bác dừng ngay tại chỗ, treo ấm nước lên bếp lửa, rồi khen chỗ này thật là tốt.

Từ cửa quán trọ đến cây cầu đá phẳng là $1024$ mét. Ngày đầu bác Lummane đi $512$ mét, ngày thứ hai $256$ mét, ngày thứ ba $128$ mét. Cô bé Alice và cậu Oliver đi theo xách ấm. Chặng đường càng ngày càng ngắn, còn buổi trà thì càng ngày càng dài. Đến tối thứ mười, ấm nước treo cách cầu đúng một mét. Bác Lummane trải chăn ngủ luôn ở đó, vì mai còn phải đi thêm nửa mét nữa.

![Hình 1. Con đường từ quán trọ đến cầu. Mỗi chiếc lều là một buổi tối. Từ tối thứ sáu trở đi thì không còn chỗ để vẽ.](figs/01-vi.svg)

Một người ngày nào cũng đi mà không bao giờ tới, thì tất cả các chặng cộng lại dài bao nhiêu?

## Oliver nói đúng

"Bằng cả con đường ạ," Oliver nói. "Cộng hết các chặng lại thì được đúng cả con đường."

Nhiều người sẽ trả lời khác. Có người bảo: cộng vô số chặng thì phải ra một quãng dài vô tận. Có người lại bảo: tổng phải hụt một tí tẹo, vì lúc nào cũng còn sót một mẩu. Oliver thì chẳng nghĩ gì đến mẩu nào. Nhưng cậu nói đúng, và hãnh diện đến mức xách ấm cả buổi mà không cần ai nhờ.

"Thế cậu cộng xong lúc nào?" Alice hỏi.

Oliver đã xong đâu. Mới cộng trên nắp ấm thôi, mà nắp ấm thì đã kín chữ.

| Ngày | Chặng trong ngày (m) | Đã đi tất cả (m) | Còn lại (m) |
|---:|---:|---:|---:|
| 1 | 512 | 512 | 512 |
| 2 | 256 | 768 | 256 |
| 3 | 128 | 896 | 128 |
| 4 | 64 | 960 | 64 |
| 10 | 1 | 1023 | 1 |

Bảng này không có dòng cuối, nên không ai cộng hết được. Nhưng hãy nhìn cột cuối cùng. Quãng còn lại lúc nào cũng dài bằng chặng vừa đi. Tất nhiên rồi: bác Lummane đi một nửa, thì nửa kia còn nguyên. Và nửa kia cứ ngắn dần, ngắn hơn bất kỳ độ dài nào bạn kể ra được.

Bây giờ ta coi cả con đường là $1$. Các chặng khi ấy là $\frac12,\frac14,\frac18$ và tiếp tục như thế. Sau $n$ ngày, quãng còn lại là $\frac1{2^n}$, trong đó $2^n$ là tích của $n$ số $2$. Gọi $s_n$ là quãng đường đi được trong $n$ ngày đầu.

$$s_n=\frac12+\frac14+\cdots+\frac1{2^n}=1-\frac1{2^n}$$

![Hình 2. Hình vuông diện tích 1 thay cho cả con đường. Mỗi ngày lấy đi một nửa phần còn lại. Phần trắng luôn to bằng mảnh vừa lấy.](figs/02-vi.svg)

## Các tổng riêng đi về đâu?

Một danh sách số dài vô tận, giữa các số là dấu cộng, gọi là một **chuỗi**. Mỗi số trong đó là một **số hạng**. Những con số $s_1,s_2,s_3,\ldots$ ghi lại dọc đường, mỗi con số cộng thêm một số hạng nữa, gọi là các **tổng riêng**. Tổng riêng nào cũng là phép cộng bình thường, cộng một lúc là xong. Với một chuỗi, ta chỉ hỏi một câu: các tổng riêng ấy đi về đâu?

Muốn nói cho chính xác, ta cần một ván cược. Bạn ra điều kiện: tổng riêng phải gần $1$ đến mức nào. Tôi chọn một ngày, và tôi thắng nếu từ ngày đó trở đi, không trừ ngày nào, tổng riêng luôn gần như bạn đòi. Bạn đòi gần bao nhiêu cũng được, nhưng bạn phải nói trước.

| Bạn đòi: cách chưa tới | Tôi đáp: từ ngày | Vì lúc ấy còn không quá |
|---:|---:|---|
| 100 m | 4 | 64 m |
| 10 m | 7 | 8 m |
| 1 cm | 17 | khoảng 8 mm |
| 1 mm | 20 | khoảng 0,98 mm |

Lần nào tôi cũng thắng, vì quãng còn lại xuống dưới mọi độ dài. Nếu có một số $S$ mà lần nào cược về $S$ tôi cũng thắng, thì $S$ là **giới hạn** của các tổng riêng. Khi đó ta nói chuỗi **hội tụ**, và gọi $S$ là **tổng** của chuỗi. Nếu không có số nào như vậy, chuỗi **phân kỳ**.

![Hình 3. Mười tổng riêng đầu tiên. Từ ngày 4 trở đi, mọi chấm đều nằm trong dải rộng 100 mét ngay dưới vạch đích.](figs/03-vi.svg)

Thế là chữ "tổng" có thêm một nghĩa mới. Dòng

$$\frac12+\frac14+\frac18+\cdots=1$$

không hứa rằng sẽ có một buổi tối bác Lummane đứng trên cầu. Dòng này nói rằng các tổng riêng tiến về $1$, không về số nào khác. Vì thế cái mẩu còn sót chẳng làm hỏng việc gì. Tổng riêng nào cũng thiếu một mẩu, còn tổng của chuỗi là nơi chúng tìm về, và nơi ấy thì không thiếu mẩu nào.

## Hai dòng số và những cặp giống nhau

Ngày trước, em gái bác Lummane cũng có một cái lệ gần giống, nhưng chia ba. Bà đi $1$, rồi $\frac13$, rồi $\frac19$, rồi $\frac1{27}$. Đi như vậy thì được bao xa? Lần này không ai cho biết trước cả con đường dài bao nhiêu.

Có một mẹo. Viết ra một tổng riêng, chẳng hạn tổng của bốn chặng đầu. Ngay dưới, viết một phần ba của tổng riêng ấy. Lấy một phần ba thì số nào cũng lùi sang phải một chỗ, thành ra hầu hết số ở dòng dưới đều có bạn giống hệt ở dòng trên.

![Hình 4. Một tổng riêng và một phần ba của tổng riêng ấy. Các cặp giống nhau triệt tiêu. Chỉ còn ô đầu của dòng trên và ô cuối của dòng dưới.](figs/04-vi.svg)

Lấy dòng trên trừ dòng dưới, các cặp giống nhau biến mất. Vậy hai phần ba của tổng riêng bằng $1-\frac1{81}$. Thêm số hạng nữa thì ô cuối thành $\frac1{243}$, $\frac1{729}$, càng lúc càng nhỏ, và tiến về $0$. Do đó hai phần ba tổng của chuỗi là $1$, và tổng của chuỗi là $\frac32$.

Mẹo này không cần đến số ba. Một chuỗi mà số hạng sau bằng số hạng trước nhân với một số $r$ cố định gọi là **chuỗi hình học**. Các số hạng của chuỗi lập thành một cấp số nhân, và $r$ là công bội. Vẫn mẹo ấy cho ta

$$1+r+r^2+\cdots+r^n=\frac{1-r^{n+1}}{1-r},\qquad 1+r+r^2+\cdots=\frac1{1-r}.$$

Công thức thứ nhất đúng với mọi $r$ khác $1$. Công thức thứ hai đòi ô cuối $r^{n+1}$ phải tiến về $0$. Khi nào thì được thế? Lấy $r=0{,}9$ rồi lật ngược phân số lên. $\frac1{0{,}9}$ lớn hơn $1{,}1$. Một số từ $1$ trở lên, nhân với $1{,}1$ thì tăng thêm ít nhất $0{,}1$. Vậy nhân $n$ lần thì được ít nhất $1+\frac n{10}$, và con số này vượt qua mọi mức. Lật ngược trở lại, $0{,}9^n$ xuống dưới mọi mức. Với số $r$ nào giữa $0$ và $1$ cũng thế, chỉ có điều $r$ càng sát $1$ thì càng chậm. Thêm dấu trừ thì ô cuối chỉ đổi bên quanh số $0$. Còn $1$ thì cứ là $1$, $-1$ thì nhảy qua nhảy lại, và ra ngoài hai số ấy thì ô cuối to mãi lên.

Vậy công thức thứ hai đúng khi và chỉ khi $r$ nằm giữa $-1$ và $1$. Oliver thử với $r=2$, và công thức bảo rằng $1+2+4+8+\cdots$ bằng $-1$. Nhưng với $r=2$, ô cuối mỗi lần một gấp đôi, các tổng riêng $1,3,7,15$ chạy đi mất hút. Chuỗi không có tổng, nên không được dùng công thức thứ hai.

Bác sĩ thì dùng $r=\frac12$. Một người mỗi sáng uống một viên thuốc $200$ miligam, và sau một ngày đêm, lượng thuốc trong máu tan mất một nửa. Uống viên đầu, trong máu có $200$ miligam, sáng hôm sau $300$, rồi $350$, rồi $375$. Liệu có tăng mãi không? Không: thuốc của tất cả các ngày cộng lại là $200\,(1+\frac12+\frac14+\cdots)=400$. Lượng thuốc tiến về $400$ và không bao giờ vượt quá. Sáng thứ tám là $398{,}4$.

![Hình 5. Lượng thuốc trong máu mỗi sáng, ngay sau khi uống. Phần nhạt màu là thuốc còn lại từ những hôm trước. Đường đứt nét là tổng của chuỗi, 400 miligam.](figs/05-vi.svg)

Hồi đi học, bạn đã gặp chuỗi kiểu này rồi, ở sau dấu phẩy. Số $0{,}999\ldots$ là $0{,}9+0{,}09+0{,}009+\cdots$. Số hạng đầu là $0{,}9$, số hạng sau bằng một phần mười số hạng trước, nên $r=\frac1{10}$ và tổng là $0{,}9\cdot\frac1{1-0{,}1}=1$. Ba dấu chấm chỉ cái nơi mà $0{,}9$, $0{,}99$, $0{,}999$ tìm về, và nơi ấy chính là cây cầu. Vậy $0{,}999\ldots$ là một tên khác của số $1$. Cũng cách ấy, $0{,}3636\ldots$ bắt đầu bằng $0{,}36$ và có $r=\frac1{100}$, nên bằng $\frac{0{,}36}{0{,}99}=\frac{36}{99}=\frac4{11}$.

## Lệ mùa đông

Mùa đông, bác Lummane theo lệ khác. Tối đầu tiên bác dừng khi còn một nửa con đường, tối thứ hai khi còn một phần ba, rồi một phần tư, rồi một phần năm. Vậy ngày thứ hai bác đi $\frac12-\frac13=\frac16$, ngày thứ ba đi $\frac13-\frac14=\frac1{12}$. Nói chung, ngày thứ $n$ bác đi $\frac1n-\frac1{n+1}=\frac1{n(n+1)}$.

![Hình 6. Bốn ngày mùa đông. Ngày sau bắt đầu bằng đúng chỗ ngày trước để lại, nên mọi số ở giữa triệt tiêu.](figs/06-vi.svg)

Cộng các chặng ấy lại, số nào ở giữa cũng gặp số đối của mình. Tổng thu lại như chiếc kính viễn vọng gập vào, nên được gọi là **tổng kiểu kính viễn vọng**:

$$\frac1{1\cdot2}+\frac1{2\cdot3}+\cdots+\frac1{n(n+1)}=1-\frac1{n+1}.$$

Vậy chuỗi này cũng có tổng bằng $1$. Chỉ có điều chậm lắm. Sau mười ngày, đi theo lệ mùa hè thì còn một mét, đi theo lệ mùa đông thì còn những $93$ mét.

## Trong phòng có mấy con mèo?

Ở quán trọ, Euclid muốn vào. Vào rồi thì muốn ra. Alice ghi số mèo trong phòng: mèo vào thì $+1$, mèo ra thì $-1$.

$$1-1+1-1+1-1+\cdots$$

Các tổng riêng là $1,0,1,0,1,0$. Oliver đóng ngoặc từng cặp, $(1-1)+(1-1)+\cdots$, và kết luận cuối cùng trong phòng có $0$ con mèo. Rồi cậu dời dấu ngoặc đi một chỗ, $1-(1-1)-(1-1)-\cdots$, và được $1$ con. Cậu sẵn lòng thỏa thuận ở mức nửa con mèo. Nhưng với số nào thì ván cược cũng thua: cứ đòi cách chưa tới một phần tư mà xem, $1$ và $0$ không thể cùng gần một chỗ đến thế. Chuỗi này không có tổng. Đóng ngoặc chẳng qua là cứ hai tổng riêng thì bỏ một: cách thứ nhất giữ lại $0,0,0$, cách thứ hai giữ lại $1,1,1$.

![Hình 7. Số mèo trong phòng. Các tổng riêng nhảy qua nhảy lại mãi, nên không tiến về số nào.](figs/07-vi.svg)

Cho nên trước khi tính toán với một tổng vô hạn, hãy hỏi xem tổng ấy có không đã. Nếu có, bạn được làm nhiều việc quen thuộc, và lý do lần nào cũng như nhau: cứ làm với các tổng riêng trước. Nhân đôi từng số hạng thì tổng riêng nào cũng gấp đôi, nên nơi chúng tìm về cũng gấp đôi.

| Bạn làm gì | Kết quả |
|---|---|
| Bỏ ba chặng đầu | Vẫn còn tổng. Tổng bớt đi $\frac78$, nên còn $\frac18$ |
| Nhân đôi từng số hạng | Tổng gấp đôi |
| Cộng hai chuỗi có tổng, theo từng số hạng | Hai tổng cộng lại với nhau |
| Đóng ngoặc trong một chuỗi có tổng | Tổng giữ nguyên, vì ta chỉ bỏ qua vài tổng riêng |

Dòng đầu tiên sẽ còn dùng hoài. Mấy số hạng đầu góp phần quyết định tổng lớn hay nhỏ, nhưng có tổng hay không thì chỉ do phần đuôi vô tận quyết định. Và phần còn phải cộng sau $n$ số hạng đầu, gọi là **phần dư**, luôn tiến về $0$ nếu chuỗi có tổng.

::: {.verse}
**Bài ca của bác Lummane**

| Còn bao nhiêu, bước nửa thôi,
| Đến chiều nhóm lửa, ta ngồi hát ca.
| Cầu kia còn một quãng xa,
| Mai đi một nửa, vẫn là dở dang.
| Hỏi rằng mấy bữa thì sang?
| Ta không tới hẳn, chỉ càng nhích thêm.
| Muốn gần bằng sợi tóc mềm?
| Cứ chờ, ta bước ít đêm là gần.
:::

## Con đường đã đi

![Hình 8. Từng bước để một tổng vô hạn có nghĩa.](figs/08-vi.svg)

Trên nắp ấm còn đúng một khoảng trống nhỏ, Alice viết vòng quanh mép:

::: {.verse}
**Tờ hóa đơn không có dòng cuối**

| Hóa đơn dài mãi không thôi,
| Đừng mong cộng hết, khỏi ngồi chờ lâu.
| Tổng riêng đi mãi về đâu?
| Cứ trông từng số, từ đầu trông ra.
| Về gần một số, chẳng xa,
| Thì con số ấy chính là tổng thôi.
| Còn như nhảy đứng nhảy ngồi,
| Hay leo lên mãi, thôi rồi, tổng đâu!
:::

Trước mặt họ là cây cầu. Cầu chưa xây xong. Những phiến đá phẳng nhô ra trên mặt nước, phiến dưới nhô ít hơn phiến trên một chút. Các bậc nhô cứ ngắn dần, ngắn dần, giống những chặng đường của bác Lummane. Vậy cây cầu ấy có phải dừng lại ở đâu đó giữa sông không?

## Bí mật toán học

> **Định nghĩa.** Cho các số thực $a_1,a_2,a_3,\ldots$ và đặt $s_n=a_1+a_2+\cdots+a_n$. Số $s_n$ là **tổng riêng** thứ $n$ của chuỗi $\displaystyle\sum_{k=1}^\infty a_k$. Chuỗi **hội tụ** về $S$ nếu với mọi $\varepsilon>0$ có một số $N$ sao cho $\lvert s_n-S\rvert<\varepsilon$ với mọi $n\ge N$. Khi đó $S$ là **tổng** của chuỗi. Nếu không có số $S$ nào như vậy, chuỗi **phân kỳ**.
>
> **Chuỗi hình học.** $\displaystyle\sum_{k=0}^\infty r^k=\frac1{1-r}$ nếu $\lvert r\rvert<1$. Nếu $\lvert r\rvert\ge1$ thì chuỗi phân kỳ.
>
> **Tổng kiểu kính viễn vọng.** Nếu $a_k=b_k-b_{k+1}$ và $b_k\to0$ thì $\displaystyle\sum_{k=1}^\infty a_k=b_1$.
>
> **Quy tắc.** Nếu $\sum a_k=A$ và $\sum b_k=B$ thì $\sum(a_k+b_k)=A+B$ và $\sum c\,a_k=cA$. Thay đổi một số hữu hạn số hạng thì chuỗi đang hội tụ vẫn hội tụ, đang phân kỳ vẫn phân kỳ. Với chuỗi hội tụ, phần dư $S-s_n$ tiến về $0$.

Cách đọc các ký hiệu: $\sum$ nghĩa là "cộng lại", dòng nhỏ bên dưới cho biết bắt đầu đếm từ đâu, còn $\infty$ ở trên cho biết không có số cuối cùng. Chữ $\varepsilon$ là điều bạn đòi trong ván cược, $N$ là ngày tôi trả lời. Hai vạch trong $\lvert s_n-S\rvert$ biến hiệu thành khoảng cách. Mũi tên trong $b_k\to0$ đọc là "tiến về": các số $b_k$ gần $0$ đến mức bạn đòi, và ở lại đó, như trong ván cược. Khi $\lvert r\rvert\ge1$, số hạng $r^k$ nào cũng có độ lớn ít nhất là $1$, nên hai tổng riêng liền nhau cách nhau ít nhất $1$. Những tổng riêng như thế không thể cùng ở gần một số.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tổng riêng | Cột thứ ba trên nắp ấm | Đổi một câu hỏi vô tận thành nhiều phép cộng làm xong được |
| Tổng của chuỗi | Các tổng riêng vào dải nào thì ở luôn trong dải ấy | Cho tổng vô hạn một nghĩa rõ ràng |
| Chuỗi hình học | Hai dòng số, các cặp giống nhau triệt tiêu | Liều thuốc, số thập phân tuần hoàn, mọi thứ giảm theo một tỉ lệ cố định |
| Tổng kiểu kính viễn vọng | Chiếc kính viễn vọng gập lại | Tìm đúng giá trị của tổng |
| Phân kỳ | Con mèo ra ra vào vào | Đừng tính toán với một tổng không có |

## Thử nghĩ xem

1. Một người khác mỗi ngày đi ba phần tư quãng còn lại, không phải một nửa. Coi cả con đường là $1$ thì tổng các chặng là bao nhiêu? Sau ba ngày, ai gần cầu hơn?
2. Ngày đầu bác Lummane mệt, chỉ đi được $10$ mét. Từ hôm sau bác lại theo lệ cũ. Tổng các chặng có còn không? Có đổi không?
3. Có người nói: "Cộng vô số số dương thì kết quả phải vô tận." Bạn cho người ấy xem cái gì?

::: {.answers}
**Lời giải.** 1. Tổng vẫn là $1$, vì $\frac34+\frac3{16}+\frac3{64}+\cdots=\frac34\cdot\frac1{1-\frac14}=1$. Người này gần cầu hơn: sau ba ngày chỉ còn $\frac1{64}$, trong khi bác Lummane còn $\frac18$. 2. Tổng vẫn có, và vẫn bằng cả con đường $1024$ mét. Từng chặng thì khác trước, nhưng mỗi ngày quãng còn lại vẫn giảm một nửa. 3. Cho xem hình vuông ở Hình 2. Mảnh nào cũng có diện tích dương, mà tất cả nằm cạnh nhau trong một hình vuông diện tích $1$, nên không tổng riêng nào vượt quá $1$.
:::

## Ghi chú lịch sử

**Thầy tu và con mèo.** Năm 1703, thầy tu người Ý Guido Grandi in một cuốn sách, trong đó có đúng cái tổng của con mèo, $1-1+1-1+\cdots$. Từ một chuỗi cho $\frac1{1+x}$ ông tính ra $\frac12$. Nhưng nếu ghép từng cặp thì chỉ thấy toàn số $0$. Trong bản thảo, Grandi viết rằng như thế là ông đã chứng minh được Chúa có thể tạo ra thế giới từ hư không. Người kiểm duyệt cho in phần toán và gạch bỏ lời bình ấy. Đến lần in thứ hai, năm 1710, lời bình mới được giữ lại. Ngày nay ta trả lời khác: các tổng riêng không tiến về số nào cả, nên chẳng có tổng nào để mà bằng $0$ hay bằng $\frac12$.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Luigi Guido Grandi", MacTutor, University of St Andrews.*
