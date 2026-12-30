---
title: Những chiếc ghế lập hội
form: 2
quote: "Hội cần một thành viên không phải làm gì cả. Cháu đã nói chuyện với con mèo rồi."
by: "Oliver, người sáng lập hội"
---

Muốn lập hội thì phải có quy tắc, có tên và có người giữ tiền. Tên thì Oliver đã nghĩ ra, còn tiền thì không có đồng nào. Về quy tắc, cậu đi hỏi bác Karrdom. Ngày xưa bác gác cửa cho một hội của những người gác cửa, và đến giờ bác vẫn thuộc lòng.

*Một: hai thành viên nhân với nhau thì ra một thành viên. Hai: có một thành viên không làm ai thay đổi. Ba: với mỗi thành viên phải có một người gỡ lại được.*

Oliver lập hội ở chiếc bàn tròn hai mươi ghế. Ghế đánh số từ $0$ đến $19$, và ở đây người ta nhân rồi đi vòng quanh, như ở mọi chiếc bàn khác trong tháp. Mèo Euclid nằm ngủ trên ghế $1$. "Thế là có quy tắc thứ hai rồi," bác Karrdom nói, vì $1\cdot a=a$.

Oliver muốn có năm thành viên, vì bánh cắt làm năm thì dễ, tính cả phần con mèo. Một hội được phép có bao nhiêu người? Và chuyện này có liên quan gì đến lọ muối chỉ ghé một nửa số ghế không?

## Ai được vào

Ghế $0$ đến xin đầu tiên. Ghế này bị từ chối theo quy tắc ba, vì đã đến $0$ thì không có đường về. Ghế $5$ cũng bị từ chối, vì $5\cdot4=20$, mà cái gì đã thành $0$ thì mất hẳn. Với $20$, những số nào gỡ lại được thì giá treo áo đã cho biết rồi: đó là các số khả nghịch $1,3,7,9,11,13,17,19$.

Cả tám số ấy họp thành một hội. Nếu gỡ được $a$ và gỡ được $b$ thì muốn gỡ $a\cdot b$, ta gỡ lần lượt từng số một. Vì thế các tích vẫn ở trong hội. Số $1$ có mặt, và nghịch đảo của một số khả nghịch cũng khả nghịch. Một tập hợp có phép nhân như thế gọi là một **nhóm**, nếu thêm một điều nữa: dấu ngoặc dời chỗ được, $(ab)c=a(bc)$. Với các con số thì điều này lúc nào cũng đúng.

![Hình 1. Bàn hai mươi ghế. Tám số khả nghịch được vào hội, và thành viên ở ghế 1 không làm ai thay đổi.](figs/01-vi.svg)

Nhưng tám người thì Oliver chê đông. Cậu lấy $1$, $3$, $7$ và $9$ rồi ngồi tính.

| nhân | 1 | 3 | 7 | 9 |
|---|---:|---:|---:|---:|
| 1 | 1 | 3 | 7 | 9 |
| 3 | 3 | 9 | 1 | 7 |
| 7 | 7 | 1 | 9 | 3 |
| 9 | 9 | 7 | 3 | 1 |

Không tích nào ra người ngoài. Một hội nằm trong một hội khác gọi là **nhóm con**. Trong bảng, mỗi hàng có đủ mặt các thành viên, mỗi người đúng một lần, vì nếu có hai tích bằng nhau $ab=ac$ thì gỡ $a$ đi là được $b=c$.

## Người thứ năm

Người thứ năm Oliver mời là $11$.

![Hình 2. Bảng nhân của hội năm người. Những tích được đánh dấu là các vị khách chưa được mời.](figs/02-vi.svg)

Tính $3\cdot11=33$ thì có $13$ đứng ngoài cửa, tính $7\cdot11$ thì có $17$, tính $9\cdot11$ thì có $19$. Theo quy tắc một, phải cho họ vào. Thế là lại đủ tám người. Cậu mời $11$ ra rồi thử $1,9,11,19$. Đó là một hội, nhưng chỉ có bốn người. Cậu thử $1$ với $9$, được một hội hai người. Cậu thử năm, sáu, bảy người theo mọi cách cậu nghĩ ra, và hội nào cũng tan, không thì lại đông thêm.

Alice kéo các ghế của hội $1,3,7,9$ thành một hàng. Rồi cô nhân cả hàng với số $11$ chưa được mời, và xếp kết quả thành hàng thứ hai: $11,13,17,19$.

![Hình 3. Tám số khả nghịch của hai mươi, xếp thành hàng. Bên trái: hội bốn người và thêm một hàng. Bên phải: hội hai người và thêm ba hàng.](figs/03-vi.svg)

Hai hàng dài bằng nhau, vì gỡ được $11$ nên các thành viên khác nhau vẫn khác nhau. Hai hàng cũng không có ai chung. Nếu $11\cdot a$ là một thành viên $b$ của hội thì $11$ bằng $b$ nhân với nghịch đảo của $a$, mà số ấy ở trong hội. Nhưng $11$ là người ngoài. Nếu còn thừa ai thì người ấy lại mở đầu hàng thứ ba, cũng theo cách như vậy.

Cho nên một hội nhỏ bao giờ cũng xếp kín hội lớn bằng những hàng dài như nhau, không hở chỗ nào, không thừa ai. Các hàng ấy gọi là **lớp kề**. Số phần tử của một nhóm con là ước của số phần tử của nhóm. Đó là **định lý Lagrange** về nhóm, của chính người đã phân xử vụ mấy chiếc đĩa của bà Domgrun. Số tám có các ước $1,2,4,8$, và $5$ không nằm trong số đó.

::: {.verse}
**Người thứ năm**

| Bốn người lập hội đã yên,
| Mời thêm mười một, đứng bên ba người.
| Năm không được, sáu cũng thôi,
| Bảy người cũng hỏng, đủ rồi tám đây.
| Tám người xếp lại cho ngay,
| Mỗi hàng bốn ghế, vừa hay hai hàng.
| Hội nào cũng phải rõ ràng,
| Chia ra cho hết, đừng mang người thừa.
:::

## Trở lại với lọ muối

Bây giờ đến chiếc bàn chín mươi bảy ghế. Ở đó mọi số từ $1$ đến $96$ đều khả nghịch. Các ghế có muối là các lũy thừa của $3$. Chúng họp thành một hội: lũy thừa nhân lũy thừa lại ra lũy thừa, $3^0$ là $1$, và vì các lũy thừa đi hết vòng thì lặp lại, cứ đi tiếp là về được chỗ cũ. Hội này có $48$ thành viên, và $48$ là ước của $96$. Hàng thứ hai bắt đầu bằng ghế $5$, chiếc ghế vẫn ngồi chờ.

"Nhưng sao không phải cả chín mươi sáu?" Oliver hỏi. Cậu giở bốn mươi tờ giấy của mình, trong đó cậu còn thử cả những ghế xuất phát khác, rồi nói: "Mười nhân mười là ba."

Cậu nói đúng, vì $100=97+3$. Do đó $3^{48}=10^{96}$, và theo định lý Fermat nhỏ thì số này là $1$. Lọ muối phải về đến nhà sau $48$ tối, vì số nhân ở mỗi bước là một bình phương. Muốn biết lọ muối có về sớm hơn không, ta chẳng cần thử hết mọi tối. Số tối phải là ước của $96$, nên chỉ cần xem vài tối là đủ.

Đến đây định lý Euler ở chỗ giá treo áo có thêm một lý do nữa. Các lũy thừa của một số khả nghịch $a$ họp thành một hội có $k$ thành viên, với $k$ là số mũ đầu tiên có $a^k\equiv1$. Số $k$ ấy gọi là **cấp** của $a$. Số thành viên của hội là ước của $\varphi(n)$, nên $a^{\varphi(n)}$ là một lũy thừa của $a^k$ và bằng $1$.

## Bác Karrdom tráo bài

Tối họp hội, bác Karrdom mang theo một bộ bài $52$ lá. Bác chỉ biết một kiểu tráo, nhưng tráo thì không sai lá nào: bác chia bộ bài thành hai nửa, mỗi nửa $26$ lá, rồi thả từng lá xuống xen kẽ, trái, phải, trái, phải, và lá trên cùng vẫn nằm trên cùng.

Đánh số các vị trí từ $0$ đến $51$, kể từ trên xuống. Lá ở vị trí $k$ chuyển đến vị trí $2k$. Nếu số ấy quá lớn thì bớt đi $51$. Vậy tráo bài chính là nhân với $2$ modulo $51$, chỉ có lá cuối cùng nằm yên.

![Hình 4. Đường đi của lá bài ở vị trí 1 qua các lần tráo của bác Karrdom. Sau tám lần tráo, lá ấy về chỗ cũ, và mọi lá khác cũng thế.](figs/04-vi.svg)

Lá ở vị trí $1$ đi đến $2,4,8,16,32$, rồi đến $64-51=13$, đến $26$, và đến $52-51=1$. Sau tám lần tráo, số của mỗi lá đã được nhân với $2^8=256=5\cdot51+1$, và bộ bài lại y như lúc đầu. Có $32$ số khả nghịch modulo $51$, và $8$ là ước của $32$. Bác Karrdom vừa tráo tám lần, lần nào bác cũng tráo tám lần cho thật kỹ. Giờ bác mới hiểu vì sao giáo sư toàn được những lá bài đẹp như nhau.

## Hai hội bốn người

Ở bàn mười hai ghế, các số khả nghịch là $1,5,7,11$, còn ở bàn năm ghế là $1,2,3,4$. Cả hai đều là hội bốn người. Có phải đó chỉ là một hội mang hai bộ tên khác nhau không?

![Hình 5. Hai hội bốn người. Các ô có số giống nhau được tô giống nhau. Ở bàn mười hai ghế, ai cũng tự gỡ được cho mình. Ở bàn năm ghế chỉ có 1 và 4.](figs/05-vi.svg)

| Bàn | Thành viên | Ai tự gỡ được cho mình | Vòng dài nhất |
|---|---|---|---|
| 12 ghế | 1, 5, 7, 11 | cả bốn | 2 |
| 5 ghế | 1, 2, 3, 4 | 1 và 4 | 4: 1, 2, 4, 3 |

Ở bàn mười hai ghế, $5\cdot5=25$, $7\cdot7=49$ và $11\cdot11=121$ đều ở ghế $1$. Không ai đi được quá hai bước. Ở bàn năm ghế, số $2$ đi qua tất cả các thành viên: $1,2,4,8\equiv3$, rồi về nhà. Đổi tên không làm cho đường đi của ai dài ra hay ngắn lại. Vậy đây là hai hội khác nhau, và muốn biết một hội thì đếm số thành viên chưa đủ. Khi đổi tên mà hội này thành đúng hội kia, kể cả bảng nhân, ta nói hai nhóm **đẳng cấu**. Bốn số khả nghịch của bàn tám ghế chính là một bản sao như thế của bàn mười hai ghế.

## Con đường đã đi

![Hình 6. Từ hội của Oliver đến hai hội bốn người.](figs/06-vi.svg)

Nửa đêm mọi người ra về, đi từng đôi, ai đi với người gỡ được cho mình: $3$ với $7$, $13$ với $17$. Các số $1$, $9$, $11$ và $19$ đi một mình. Rốt cuộc Oliver có một hội tám người. Bánh cắt làm tám phần, và thành viên ở ghế $1$ phải đánh thức mới chịu dậy ăn.

::: {.verse}
**Con mèo ở ghế một**

| Ai gặp ai cũng đổi
| Thành một người thứ ba.
| Riêng con mèo ghế một,
| Gặp rồi, ta vẫn ta.
|
| Không mèo, ai biết được
| Thế nào là trở về?
| Về là đi đến chỗ
| Con mèo nằm ngủ mê.
:::

Bà Domgrun bảo trên ghế thì chuyện gì chẳng êm đẹp. Trong bếp của bà có tách, có dây, có một chiếc đồng hồ không kim, và chẳng thứ nào từng học định lý. Liệu chúng có làm giống như những chiếc ghế không?

## Bí mật toán học

> **Nhóm.** Một tập hợp có tích $ab$ của hai phần tử bất kỳ là một nhóm nếu $(ab)c=a(bc)$, nếu có phần tử $e$ sao cho $ea=ae=a$ với mọi $a$, và nếu mỗi $a$ có nghịch đảo $a^{-1}$ với $aa^{-1}=a^{-1}a=e$. Nhóm gọi là giao hoán (nhóm Abel) nếu luôn có $ab=ba$.
>
> **Các số khả nghịch.** Các lớp khả nghịch modulo $n$ lập thành một nhóm giao hoán $(\mathbb Z/n\mathbb Z)^\times$ có $\varphi(n)$ phần tử.
>
> **Định lý Lagrange.** Cho $H$ là nhóm con của nhóm hữu hạn $G$. Các lớp kề $gH$ có cùng số phần tử và chia $G$ thành những phần rời nhau. Vì thế số phần tử của $H$ là ước của số phần tử của $G$.
>
> **Cấp.** Cấp của $a$ là số $k\ge1$ nhỏ nhất có $a^k=e$. Cấp là ước của số phần tử của $G$. Với các số khả nghịch, điều này cho ta định lý Euler $a^{\varphi(n)}\equiv1\pmod n$.
>
> **Hai mặt số.** Nếu $\gcd(m,n)=1$ thì nhóm $(\mathbb Z/mn\mathbb Z)^\times$ đẳng cấu với nhóm các cặp $(\mathbb Z/m\mathbb Z)^\times\times(\mathbb Z/n\mathbb Z)^\times$.
>
> **Tích của tất cả.** Trong một nhóm giao hoán hữu hạn, tích của mọi phần tử bằng tích của những phần tử có $g^2=e$. Khi môđun là số nguyên tố $p$, đó là $1$ và $-1$, và ta được định lý Wilson.

Cách đọc các ký hiệu: $\mathbb Z/n\mathbb Z$ chỉ các lớp đồng dư modulo $n$, và dấu nhân nhỏ ở trên có nghĩa là "chỉ lấy các lớp khả nghịch". $gH$ là hàng bắt đầu bằng $g$, gồm mọi tích $gh$ với $h$ thuộc $H$. Dấu nhân giữa hai nhóm chỉ các cặp, mỗi bên góp một phần tử, và khi nhân thì nhân riêng từng chỗ.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Nhóm | Ba quy tắc của hội | Nói một lần điều đúng cho mọi chiếc bàn |
| Nhóm con | Hội bốn người ở bàn hai mươi ghế | Tìm những thế giới nhỏ trong một thế giới lớn |
| Lớp kề | Hàng ghế thứ hai | Hiểu vì sao có quan hệ ước số |
| Cấp của $a$ | Tám lần tráo của bác Karrdom | Biết khi nào mọi thứ trở lại như cũ |
| Đẳng cấu | Hội ở bàn tám và bàn mười hai ghế | Biết một hội thì biết luôn hội kia |

## Thử nghĩ xem

1. Trong các số khả nghịch của bàn chín ghế có những hội nào? Trước khi tính, bạn loại được những số thành viên nào?
2. Với tám lá bài, sau bao nhiêu lần tráo kiểu bác Karrdom thì bộ bài lại như cũ?
3. Các số khả nghịch modulo $10$ là $1,3,7,9$. Hội này đẳng cấu với hội của bàn năm ghế hay của bàn mười hai ghế?

::: {.answers}
**Lời giải.** 1. Có sáu số khả nghịch là $1,2,4,5,7,8$. Số thành viên chỉ có thể là $1,2,3,6$. Các hội là $\{1\}$, $\{1,8\}$, $\{1,4,7\}$ và cả sáu số. 2. Bây giờ là phép nhân với $2$ modulo $7$. Các lũy thừa là $2,4,8\equiv1$, nên ba lần tráo là đủ. 3. Với hội của bàn năm ghế. Các lũy thừa của $3$ là $1,3,9,7$, nên có một thành viên đi qua cả bốn. Ở bàn mười hai ghế không thành viên nào làm được như vậy.
:::

## Ghi chú lịch sử

**Mười tám tiếng kéo chuông.** Trong lối kéo chuông đổi thứ tự, ở mỗi lượt mỗi quả chuông trong tháp kêu đúng một lần, và lượt sau là một thứ tự khác. Với tám quả chuông có $8!=40\,320$ thứ tự. Ngày 27 tháng 7 năm 1963, tại xưởng đúc chuông Loughborough, một nhóm người bắt đầu kéo cho hết, lúc bảy giờ kém tám phút sáng. Họ xong lúc một giờ kém mười đêm hôm đó, sau $17$ tiếng $58$ phút. Người kéo chuông nhớ một chuỗi dài nhờ các khối làm theo cùng một kiểu. Trong một ví dụ bốn quả chuông mà hai tác giả đưa ra, các khối ấy là những lớp kề của một hội nhỏ. Những chuỗi như thế đã vang lên từ đầu thế kỷ 17, rất lâu trước khi có từ "nhóm".

*Nguồn: Burkard Polster và Marty Ross, "Ringing the changes", tạp chí Plus.*

**Euler đã xếp hàng rồi.** Năm 1761, Euler nghiên cứu số dư của các lũy thừa của một số. Ông đưa ra một ví dụ về một hội chia thành các hàng, như Alice chia những chiếc ghế, và chứng minh một trường hợp riêng của định lý về số thành viên. Ông chưa có tên gọi cho thứ ấy. Évariste Galois viết từ *groupe* năm 1830, trong một bài mãi đến năm 1846 mới được in. Năm 1854, Arthur Cayley định nghĩa nhóm một cách tổng quát, kèm theo một bảng nhân giống bảng của Oliver.

*Nguồn: J. J. O'Connor và E. F. Robertson, "The development of group theory", MacTutor History of Mathematics Archive; Jeff Miller, "Earliest Known Uses of Some of the Words of Mathematics (G)".*
