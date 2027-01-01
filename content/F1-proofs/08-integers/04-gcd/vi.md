---
title: Cây thước dài nhất vừa cả hai
form: 2
quote: "Thất lạc 414 đốt dây còn tốt. Ai nhặt được, xin vui lòng đứng dậy khỏi chỗ dây ấy."
by: "Mẩu giấy ghim cạnh ổ của con mèo"
---

Cái cổng mới của bác thợ đá ai cũng khen, chỉ phải tội hai bên cổng còn hai chỗ trống. Bên trái, từ bức tường cũ đến cột cổng, tường thiếu mất $252$ đốt. Bên phải, từ cột kia đến vách núi, thiếu $198$ đốt. Bác muốn lấp cả hai chỗ bằng những viên đá dài như nhau, mà phải là viên nguyên, vì viên nào để đến phút chót mới cắt thì y như rằng cắt nhầm phía. Đá lại phải càng dài càng tốt. Mỗi mạch nối giữa hai viên đều tốn vôi, và gió cứ nhằm mạch nối mà chui vào. Khi tính, bác bỏ qua các mạch nối, vì bác đẽo viên nào cũng ngắn hơn thước một tí.

"Thước số 1 thì vừa cả hai chỗ đấy," bác nói. "Nhưng tường xây bằng đá dài một đốt, người ta gọi là đống sỏi."

Cây thước dài nhất vừa cả hai chỗ trống là cây nào, và tìm ra nó bằng cách gì?

![Hình 1. Cái cổng mới. Một cây thước phải đo vừa khít cả hai chỗ trống.](figs/01-vi.svg)

Oliver biết cách. Cứ thử hết là ra. Thước dài hơn $198$ đốt thì không lọt vào chỗ trống bên phải, nên chỉ còn $198$ cây, mỗi cây phải thử ở cả hai chỗ. Tổng cộng $396$ lần thử. Cậu cắp thước số 1 vào nách rồi đi.

::: {.verse}
**Danh sách của Oliver**

| Thử từ thước một, thước hai,
| Chín mươi chín thước, miệt mài chưa ngơi.
| Chín mươi chín nữa đứng mời.
| Đo xong thước cuối, mặt trời lặn lâu.
:::

## Mẩu dây thừa ra

Alice không động đến cây thước nào. Cô bé căng một sợi dây ngang chỗ trống bên trái rồi cắt, căng sợi nữa ngang chỗ trống bên phải rồi cắt. Cô đặt hai sợi nằm cạnh nhau trên cỏ, đầu bên trái so cho bằng. Sợi dài thừa ra $252-198=54$ đốt.

Cô chưa biết cây thước cần tìm dài bao nhiêu. Nhưng cô biết được một điều về cây thước ấy. Thước nào vừa cả hai sợi thì cũng vừa phần hơn của sợi dài so với sợi ngắn, như ta đã thấy ở truyện 8.2. Nghĩa là **thước ấy vừa mẩu thừa ra**. Đi ngược lại cũng được. Thước nào vừa sợi ngắn và vừa mẩu thừa thì vừa cả hai khi nối chúng lại, mà nối lại thì chính là sợi dài.

Vậy những cây thước vừa cả $252$ lẫn $198$ cũng chính là những cây vừa cả $198$ lẫn $54$. Không cần đến sợi dài nữa. Alice cắt sợi ấy ở đúng chỗ sợi ngắn kết thúc, giữ lại mẩu $54$ đốt và thả khúc kia xuống.

![Hình 2. Nhát cắt đầu tiên. Những thước vừa hai sợi ở trên cũng là những thước vừa hai sợi ở dưới.](figs/02-vi.svg)

Khúc dây chưa kịp chạm cỏ thì con mèo Euclid đã đớp lấy, tha về ổ.

Bây giờ câu hỏi vẫn y như cũ, chỉ có dây là ngắn hơn. Thế là Alice làm lại như vừa rồi: đặt sợi dài cạnh sợi ngắn, cắt, giữ sợi ngắn và mẩu thừa ra. Ở nhát thứ hai, mẩu thừa $144$ dài hơn sợi ngắn $54$. Vậy sang dòng sau, nó thành sợi dài.

| Nhát cắt | Sợi dài | Sợi ngắn | Mẩu thừa | Phần của mèo |
|---:|---:|---:|---:|---:|
| 1 | $252$ | $198$ | $54$ | $198$ |
| 2 | $198$ | $54$ | $144$ | $54$ |
| 3 | $144$ | $54$ | $90$ | $54$ |
| 4 | $90$ | $54$ | $36$ | $54$ |
| 5 | $54$ | $36$ | $18$ | $36$ |
| 6 | $36$ | $18$ | $18$ | $18$ |

Sau sáu nhát, trong tay cô là hai sợi dây cùng dài $18$ đốt, chẳng còn mẩu nào thừa ra. Thước dài nhất vừa cả hai sợi ấy là cây nào? Là chính cây $18$. Và vì qua mỗi nhát cắt, những cây thước vừa được vẫn y nguyên, $18$ cũng là cây dài nhất cho hai chỗ trống bên cổng.

Số chia hết cả $a$ lẫn $b$ gọi là **ước chung** của hai số ấy. Số lớn nhất trong các ước chung gọi là **ước chung lớn nhất**, ở trường viết tắt là ƯCLN, còn ở đây viết là $\gcd(a,b)$. Vậy $\gcd(252,198)=18$. Cách làm bằng kéo có tên là **thuật toán Euclid**, theo tên người đã chép nó lại khoảng $2300$ năm trước. Con mèo trùng tên với ông, và đinh ninh rằng ông được đặt tên theo mình.

![Hình 3. Cả sáu nhát cắt. Màu xanh là phần Alice giữ, màu xám là phần của mèo.](figs/03-vi.svg)

## Một lý do, hai nửa

Lý do vừa rồi gồm hai nửa, mỗi nửa lo một việc.

**Lượt đi xuống** không để rơi mất cây nào. Thước vừa cả hai chỗ trống thì vừa mẩu tiếp theo, rồi vừa mẩu sau nữa, xuống tới $18$. Mà thước vừa $18$ thì không dài quá $18$. Vậy không có thước nào dài hơn $18$ mà vừa cả hai chỗ trống. Nhưng bản thân cây $18$ có vừa không? Nửa này chưa trả lời.

**Lượt đi lên** không để lọt thêm cây nào. $18$ vừa $18$ và vừa $36$. Nên vừa $36+18=54$. Nên vừa $3\cdot54+36=198$. Nên vừa $198+54=252$. Ai chưa tin có thể ra ổ mèo mà đo. Mỗi khúc dây ở đó đều bằng một số nguyên lần cây thước $18$.

![Hình 4. Lượt đi lên. Thước 18 vừa hai sợi cuối, nên vừa mọi sợi mà từ đó chúng được cắt ra.](figs/04-vi.svg)

Đến trưa, giáo sư Abel ghé qua và cũng muốn thử. Ông lấy hai sợi, $8$ đốt và $3$ đốt. Ông cắt đi $3$ đốt hai lần, còn $2$. Rồi ông làm tiếp với $8$ và $2$, vì ông đâm ra quyến luyến sợi dài, sợi tốt nhất, bỏ đi thì tiếc. Thước số 2 vừa cả hai, và ông tưởng đó là đáp số. Nhưng thước số 2 đâu có vừa sợi $3$. Phải làm tiếp với $3$ và $2$, tức là sợi ngắn và mẩu thừa, và khi ấy chỉ có thước số 1 là vừa. Lượt đi lên cần đến sợi ngắn, vì thiếu nó thì không ai nối lại được sợi dài.

![Hình 5. Cắt xong phải giữ sợi ngắn. Giữ sợi dài là quên mất số 3.](figs/05-vi.svg)

## Ba nhát cắt là một phép chia

Ở các nhát 2, 3 và 4, cùng một khúc $54$ được cắt khỏi $198$, đến khi còn chưa đầy $54$. Việc này ta quen từ truyện 8.3. Đó là xếp đá lên xe, và viết một dòng là xong: $198=3\cdot54+36$. Vậy có thể thay ngay sợi dài bằng số dư.

| Dài | Ngắn | Thương | Số dư | Viết thành đẳng thức |
|---:|---:|---:|---:|---|
| $252$ | $198$ | $1$ | $54$ | $252=1\cdot198+54$ |
| $198$ | $54$ | $3$ | $36$ | $198=3\cdot54+36$ |
| $54$ | $36$ | $1$ | $18$ | $54=1\cdot36+18$ |
| $36$ | $18$ | $2$ | $0$ | $36=2\cdot18+0$ |

Số ngắn và số dư của dòng trên trở thành hai số của dòng dưới. Gặp số dư $0$ thì dừng. Thước nào cũng vừa $0$, nên với cặp $18$ và $0$, thước dài nhất là $18$. **Số dư cuối cùng khác $0$ chính là đáp số.** Nếu ngay phép chia đầu đã dư $0$ thì đáp số là số ngắn.

Có chắc sớm muộn gì cũng gặp số dư $0$ không? Số dư sau bao giờ cũng nhỏ hơn số dư trước, mà tất cả đều là số nguyên không âm. Một dãy như vậy không thể giảm mãi, theo Điều 8 trên tấm bảng ở truyện 8.1. Có khi dãy xuống tận $1$. Từ $21$ và $13$, ta được $8,5,3,2,1$ rồi mới đến $0$. Ở đó chỉ có thước số 1 là vừa, và bác thợ đành xây tường bằng sỏi.

## Vì sao nhanh đến thế

Với $252$ và $198$ thì ngồi đợi Oliver về cũng được. Với hai số có $50$ chữ số thì chẳng ai sống đủ lâu để thử hết các cây thước. Còn cây kéo thì sao?

Số dư luôn **ngắn hơn một nửa sợi dài**. Có hai trường hợp. Nếu sợi ngắn không quá nửa sợi dài thì số dư còn ngắn hơn nữa, vì số dư bé hơn sợi ngắn. Nếu sợi ngắn dài quá nửa thì chỉ cắt được một lần, và phần thừa ra chưa đến một nửa.

![Hình 6. Hai trường hợp. Số dư màu cam không bao giờ chạm tới điểm giữa của sợi dài.](figs/06-vi.svg)

Giờ ta theo dõi số dư $54$ trong bảng ở trên. Nó sinh ra ở dòng một, nơi sợi dài là $252$. Ở dòng hai nó là sợi ngắn, đến dòng ba nó là sợi dài. Lúc nào cũng thế: số dư ở dòng này, xuống thêm hai dòng, sẽ thành sợi dài. Vậy cứ qua hai phép chia, sợi dài còn chưa đến một nửa.

Một số có $50$ chữ số thì chia đôi được mấy lần? Số ấy nhỏ hơn $10^{50}$. Vì $10$ nhỏ hơn $16=2^4$, nên $10^{50}$ nhỏ hơn $2^{4\cdot50}=2^{200}$. Chia đôi $200$ lần thì còn lại chưa đến $1$, mà số nguyên không âm nhỏ hơn $1$ chỉ có $0$. Vậy nhiều nhất $2\cdot200=400$ phép chia là đủ. Máy tính làm xong trước khi bạn kịp đọc hết mấy chữ "ước chung lớn nhất".

Rút gọn phân số cũng là việc ấy. Với $\frac{198}{252}$, ta tìm cây thước dài nhất vừa cả tử lẫn mẫu. Đó là $18$, và vì $198=11\cdot18$, $252=14\cdot18$, phân số bằng $\frac{11}{14}$. Với bức tường thì đó là $11$ viên bên phải và $14$ viên bên trái, mỗi hàng $25$ viên.

Chiều tối, Oliver mang về hai danh sách. Các thước $1,2,3,6,9$ và $18$ có mặt trong cả hai. Cây dài nhất là $18$, điều mà Alice đã biết từ sáng. Còn con mèo thì đang ngủ trên $414$ đốt dây.

## Con đường đã đi

![Hình 7. Cách cắt dây dựa vào hai điều: những thước vừa được vẫn y nguyên, còn dây thì ngắn dần.](figs/07-vi.svg)

Muốn tìm thứ vừa với cả hai, ta có thể thay sợi dài bằng mẩu thừa ra. Các số nhỏ dần, còn những cây thước vừa được thì vẫn y nguyên.

::: {.verse}
**Phần của mèo**

| Hai dây so khớp một đầu,
| Sợi dài thừa mẩu phía sau, cắt rời.
| Giữ dây ngắn, giữ mẩu thôi,
| Thước vừa đôi trước, vừa đôi dây này.
|
| Hết phần thừa, kéo dừng tay.
| Mèo ôm đống vụn, ngủ ngày thật êm.
| Đem cây thước nọ đo thêm,
| Khúc nào cũng khít, mèo xem gật gù.
:::

Từ $252$ và $198$, Alice đã có được $54$, rồi $36$, rồi $18$, mà chỉ toàn lấy độ dài này bớt đi độ dài kia. Nếu được cộng vào và bớt đi bao nhiêu lần tùy thích, thì từ hai độ dài còn đo được những gì nữa?

## Bí mật toán học

> **Định nghĩa.** Cho hai số nguyên $a$ và $b$ không đồng thời bằng $0$. **Ước chung lớn nhất** $\gcd(a,b)$ là số nguyên lớn nhất chia hết cả $a$ lẫn $b$. Ta quy ước thêm $\gcd(0,0)=0$.
>
> **Bước Euclid.** Nếu $a=qb+r$ thì các ước chung của $a$ và $b$ cũng chính là các ước chung của $b$ và $r$. Do đó
>
> $$\gcd(a,b)=\gcd(b,r).$$
>
> **Thuật toán Euclid.** Cho $a\ge0$ và $b\ge0$. Chừng nào $b$ còn khác $0$, thay cặp $a,b$ bằng cặp $b,\ a\bmod b$. Thuật toán dừng sau nhiều nhất $b$ phép chia, và lúc đó số thứ nhất là $\gcd(a,b)$.

Cách đọc các ký hiệu: $\gcd(252,198)=18$ đọc là "ước chung lớn nhất của 252 và 198 bằng 18". Ước chung lớn nhất lúc nào cũng có, vì $1$ là một ước chung, và nếu $a$ khác $0$ thì không ước chung nào vượt quá $\lvert a\rvert$. Dấu không ảnh hưởng gì, nên $\gcd(-252,198)$ cũng bằng $18$. Với cặp $0$ và $0$, số nào cũng là ước chung và không có số lớn nhất. Vì thế mới phải quy ước giá trị $0$. Trong bước Euclid, $a-qb=r$ là lượt đi xuống, $qb+r=a$ là lượt đi lên. Số dư đầu tiên nhỏ hơn $b$, và số dư sau luôn nhỏ hơn số dư trước. Vậy sau nhiều nhất $b$ phép chia thì gặp $0$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Ước chung | Cây thước vừa cả hai chỗ trống | Đo hai vật bằng một cây thước |
| Bước Euclid | Giữ sợi ngắn và mẩu thừa | Làm số nhỏ đi mà câu hỏi giữ nguyên |
| Đi xuống, đi lên | Không rơi mất cây nào, không lọt thêm cây nào | Biết chắc đáp số đúng |
| Chia đôi | Số dư không chạm tới điểm giữa | Biết vì sao nhanh |

## Thử nghĩ xem

1. Nếu bắt đầu thuật toán bằng số nhỏ trước, tức là $198$ rồi mới đến $252$, thì chuyện gì xảy ra?
2. Oliver tìm được sáu cây thước vừa cả hai chỗ trống: $1,2,3,6,9,18$. Đó cũng đúng là những cây thước vừa $18$. Vì sao đây không phải chuyện tình cờ?
3. Có chỗ trống thứ ba thiếu $120$ đốt. Làm thế nào tìm được thước dài nhất vừa cả ba chỗ mà khỏi làm lại từ đầu?

::: {.answers}
**Lời giải.** 1. Dòng đầu tiên là $198=0\cdot252+198$. Cặp tiếp theo là $252$ và $198$, vậy phép chia đầu chỉ đổi chỗ hai số. 2. Qua mỗi bước, những thước vừa được vẫn y nguyên, cho đến cặp $18$ và $0$. Thước nào cũng vừa $0$, nên chỉ còn đòi hỏi vừa $18$. Với hai số nào cũng vậy: các ước chung chính là các ước của ước chung lớn nhất. 3. Thước vừa hai chỗ đầu là thước vừa $18$. Vậy chỉ cần tìm thước dài nhất cho $18$ và $120$: $120=6\cdot18+12$, $18=1\cdot12+6$, $12=2\cdot6+0$. Đó là thước số 6.
:::

## Ghi chú lịch sử

**Cây kéo của Euclid.** Cách cắt này mở đầu Quyển VII trong bộ Cơ sở của Euclid, ở hai mệnh đề đầu tiên. Số nhỏ được bớt khỏi số lớn, hết lần này đến lần khác. Ta chỉ cần một mệnh đề, ông viết thành hai, vì người Hy Lạp thời ấy chưa coi đơn vị là một số, nên trường hợp kết thúc ở $1$ phải xét riêng. Trong Quyển X, Euclid làm như vậy với những độ dài không đếm bằng đơn vị nguyên. Theo ông, nếu mẩu còn lại không bao giờ đo vừa mẩu trước nó, thì hai độ dài hoàn toàn không có thước chung. Khi ấy cây kéo cắt mãi không dừng.

*Nguồn: Euclid, Cơ sở, VII.1, VII.2 và X.2, kèm chú giải của D. E. Joyce, Đại học Clark.*

**Cặp số chậm nhất.** Thuật toán Euclid có thể kéo dài đến đâu? Gabriel Lamé trả lời câu này năm 1844: số phép chia không bao giờ vượt quá năm lần số chữ số của số nhỏ hơn. Những cặp chậm nhất là hai số đứng cạnh nhau trong dãy $1,2,3,5,8,13,21,\dots$, trong đó mỗi số bằng tổng hai số đứng trước. Ở những cặp ấy, trừ dòng cuối, dòng nào sợi ngắn cũng chỉ cắt được đúng một lần, nên mỗi lần cắt đi ít hết mức. Dãy số này mang tên Fibonacci, và chứng minh của Lamé thường được gọi là ứng dụng thực tế đầu tiên của dãy. Cặp $21$ và $13$ mà bạn vừa gặp là một cặp như thế.

*Nguồn: MacTutor, "Gabriel Lamé"; A. Bogomolny, "Lamé's Theorem", Cut the Knot; E. W. Weisstein, "Euclidean Algorithm", MathWorld.*
