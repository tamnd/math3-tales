---
title: Mỗi thứ một quả cân
form: 2
quote: "Xin đừng gọi xuống hỏi một con số bất kỳ. Hãy gọi sữa."
by: "Mẩu giấy dán cạnh chuông đêm của khách sạn ông Bodmur"
---

Khách trọ hay đãng trí, cho nên chìa khóa nào trong khách sạn của ông Bodmur cũng đeo một cục chì. Chưa ai rời thị trấn mà còn chìa khóa trong túi. Phòng đánh số $1,2,3$, cứ thế mãi, không có phòng cuối cùng, chìa treo trên một tấm bảng dài, và tấm bảng treo trên một cái đinh. Cái đinh chịu được đúng một cân. Xưa nay chưa ai bắt nó chịu hơn.

Những cục chì còn có việc thứ hai. Mỗi đêm có đúng một vị khách rung chuông xin một cốc sữa nóng. Trước khi chuông rung thì không ai biết đó là ai. Nhưng cục chì trên mỗi chìa cho biết tiếng chuông dễ đến từ phòng ấy tới đâu: nửa cân là xác suất $\tfrac12$, một phần tư cân là $\tfrac14$. Tất cả các chìa gộp lại nặng một cân, vì thế nào cũng có người rung chuông.

Cậu Oliver nhìn dọc tấm bảng và thấy những chìa đầu thì nặng, những chìa sau thì nhẹ. Cậu thấy bất công quá. Khách ở phòng $700$ cũng biết khát chứ. Trong lúc người khuân hành lý còn đang vác cái rương leo cầu thang, Oliver tháo chì xuống và treo lại từ chìa số $1$, chìa nào cũng nặng như nhau.

## Tấm bảng rơi

Cậu nghĩ một phần nghìn cân là khiêm tốn lắm rồi. Cậu treo lên chìa số $1$, số $2$, số $3$. Đến chìa số $1000$ thì vừa đầy một cân. Cậu treo nốt chìa số $1001$, và cái đinh bật khỏi tường.

Lỗi không phải ở con số một phần nghìn. Cứ lấy một cục chì nhẹ hơn, nhẹ bao nhiêu tùy bạn, miễn là lớn hơn $0$. Một phần triệu cân thì sau một triệu chìa cũng đầy. Bao giờ cũng có một số chìa đủ làm đầy một cân, mà đằng sau vẫn còn vô số chìa chưa có chút chì nào. Còn nếu không chìa nào có chì cả? Khi ấy tấm bảng treo rất vững. Có điều nó nặng $0+0+0+\cdots=0$ chứ không phải một cân, cứ như chẳng bao giờ có ai rung chuông.

![Hình 1. Chìa nào cũng nặng như nhau. Hoặc tổng vượt quá một cân, hoặc tổng nằm im ở 0.](figs/01-vi.svg)

Không còn cách thứ ba: **với vô hạn phòng xếp thành một danh sách, không có cách chọn nào công bằng.** Với một nghìn phòng thì có, với một triệu phòng cũng có. Ai bảo *hãy nghĩ một số tự nhiên bất kỳ, số nào cũng có cơ hội như nhau* là đang đòi một thứ không hề tồn tại. Ông Bodmur không ngạc nhiên. Theo kinh nghiệm của ông, sự công bằng chỉ đi được đến quãng cuối dãy hành lang thứ nhất.

## Những tấm bảng treo được

Không chia đều được thì chia thế nào? Cả đời ông Bodmur đã thử nhiều tấm bảng. Cái đinh chịu mọi tấm bảng, miễn là đủ hai điều: không phần nặng nào dưới $0$, và tất cả gộp lại đúng một cân. Dưới đây là bốn tấm, hàng nào cũng có tổng bằng $1$.

| Tấm bảng | Phòng 1 | Phòng 2 | Phòng 3, 4 | Từ phòng 5 trở đi |
|---|---:|---:|---:|---:|
| Bảng chia đôi | 1/2 | 1/4 | 1/8; 1/16 | 1/16 |
| Bảng chậm | 1/2 | 1/6 | 1/12; 1/20 | 1/5 |
| Mặt 6 đầu tiên của xúc xắc | 0,167 | 0,139 | 0,116; 0,096 | 0,482 |
| Chỉ có phòng 3 | 0 | 0 | 1; 0 | 0 |

Tấm thứ nhất ta đã gặp ở đồng xu của người khuân hành lý. Tấm thứ ba làm theo cách ấy với một con xúc xắc: mặt 6 đầu tiên ra ở lần gieo $1$ với xác suất $\tfrac16$, ở lần $2$ với xác suất $\tfrac56\cdot\tfrac16$, vân vân. Ở tấm cuối cùng, phòng $3$ giữ trọn một cân, vì chắc chắn ông thẩm phán sẽ rung chuông. Tấm ấy cũng đúng luật.

Bảng chậm treo $\tfrac1{n(n+1)}$ lên chìa số $n$. Vì sao gộp lại đúng một cân? Alice lại lấy dải giấy ra cắt, lần này cắt ở $\tfrac12$, ở $\tfrac23$, ở $\tfrac34$, ở $\tfrac45$. Từ $\tfrac12$ đến $\tfrac23$ dài $\tfrac16$, từ $\tfrac23$ đến $\tfrac34$ dài $\tfrac1{12}$. Đó chính là các phần nặng. Sau chìa số $n$, dải giấy đã cắt đến $\tfrac n{n+1}$ và còn lại $\tfrac1{n+1}$. Phần còn lại rồi sẽ nhỏ hơn mọi mẩu giấy vụn, vậy tổng là $1$.

![Hình 2. Bảng chậm vẽ thành dải giấy. Sau chìa số n còn lại 1/(n+1).](figs/02-vi.svg)

Hai tấm bảng đầu đều mở đầu bằng $\tfrac12$ và nhẹ dần từng chìa một. Nhưng càng về sau chúng càng khác nhau. Xác suất để chuông reo từ phòng $10$ hoặc xa hơn nữa là bao nhiêu? Với bảng chia đôi là $\tfrac1{2^9}=\tfrac1{512}$, chừng $0{,}002$. Với bảng chậm là $\tfrac1{10}$, và ngay từ phòng $1000$ trở đi vẫn còn $\tfrac1{1000}$.

![Hình 3. Hai tấm bảng mở đầu giống nhau. Cột cuối gộp mọi phòng từ 10 trở đi.](figs/03-vi.svg)

Còn cả một tập hợp phòng, chẳng hạn mọi phòng số chẵn, thì sao? Cứ cộng chì trên các chìa của chúng. Với bảng chia đôi ta được $\tfrac14+\tfrac1{16}+\cdots=\tfrac13$, như đã thấy trong ván cá của người khuân hành lý. Cứ hai phòng thì có một phòng chẵn, nhưng xác suất không phải là một nửa, vì các chìa lẻ nặng hơn.

## Chìa khóa trên sàn

Bấy giờ mọi thứ nằm cả trên sàn, vô số chìa khóa cùng những cục chì. Ông Bodmur muốn treo lại bảng chia đôi. Họ nhặt chìa theo thứ tự tìm thấy: chìa $2$ trước, rồi $1$, rồi $4$, rồi $3$, rồi $6$ và $5$. Oliver đọc to các tổng, và cậu lo. Cộng vô hạn số theo một thứ tự khác thì có ra kết quả cũ không?

| Chìa nhặt được | 2 | 1 | 4 | 3 | 6 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| Phần nặng | 1/4 | 1/2 | 1/16 | 1/8 | 1/64 | 1/32 |
| Tổng đến lúc ấy | 1/4 | 3/4 | 13/16 | 15/16 | 61/64 | 63/64 |

Trông thì ổn, nhưng sáu chiếc chìa chưa phải là một lý do. Alice tìm được một lý do đúng cho mọi thứ tự.

*Oliver không bao giờ được quá một cân.* Dù nhặt đến lúc nào, trong tay cậu cũng chỉ có hữu hạn chìa. Nếu số lớn nhất trong đó là $578$ thì chúng đều thuộc $578$ chìa đầu tiên của tấm bảng cũ. Vậy chúng không nặng hơn chừng ấy chìa, tức là chưa đến một cân.

*Cậu cũng không được ít hơn.* Hãy xét $578$ chìa đầu tiên của tấm bảng cũ. Chìa nào trước sau cũng được nhặt, nên đến một lúc nào đó Oliver có đủ cả $578$ chìa ấy, có khi còn thêm vài chìa khác. Từ lúc ấy, tổng của cậu ít nhất bằng tổng của chúng. Với một nghìn chìa đầu, một triệu chìa đầu cũng vậy, mà chừng ấy chìa thì muốn gần một cân bao nhiêu cũng được. Vậy các tổng của Oliver cũng chạy tới một cân.

![Hình 4. Cùng những chiếc chìa theo hai thứ tự. Các mảnh đổi chỗ cho nhau, còn dải giấy vẫn đầy như trước.](figs/04-vi.svg)

Cô đã dùng điều kiện không phần nặng nào dưới $0$ ở chỗ nào? Ở chỗ nói rằng nắm ít chìa thì không nặng hơn nắm nhiều chìa. Một lát bánh mì nướng $-0{,}6$ sẽ làm hỏng câu ấy. Và hỏng thật: $1-\tfrac12+\tfrac13-\tfrac14+\cdots$ chạy tới khoảng $0{,}693$. Cũng những số ấy mà cộng theo thứ tự khác, cứ hai số mang dấu cộng rồi đến một số mang dấu trừ, thì chạy tới khoảng $1{,}040$. Hai kết quả này do máy tính cộng ra, còn lý do thì thuộc về môn học các tổng vô hạn. Vậy khi tính phần nặng của một tập hợp phòng, cộng theo thứ tự nào cũng được, chính vì không phần nặng nào dưới $0$.

## Những cái giỏ

Chia phần nặng như thế thì có thỏa đủ ba điều luật không? Hai điều đầu thì thấy ngay: không phần nặng nào dưới $0$, và gộp lại đúng một cân. Điều thứ ba nói về các tập hợp rời nhau từng đôi, và để thử, ông Bodmur mang ra những cái giỏ.

Ông bắt đầu với hai giỏ, một giỏ cho chìa lẻ, một giỏ cho chìa chẵn. Với bảng chia đôi, các chìa chẵn nặng $\tfrac13$. Các chìa lẻ nặng gấp đôi, tức là $\tfrac23$, vì chìa $1$ nặng gấp đôi chìa $2$, chìa $3$ nặng gấp đôi chìa $4$, cứ thế mãi. Hai giỏ cộng lại có đúng là một cân không? Alice bốc ở mỗi giỏ một nắm. Các chìa $1,3,5,7$ nặng $\tfrac{85}{128}\approx0{,}664$, các chìa $2,4,6,8$ nặng $\tfrac{85}{256}\approx0{,}332$. Gộp hai nắm lại thì được tám chìa đầu tiên, nặng $\tfrac{255}{256}\approx0{,}996$. Bốc nắm càng to thì các số càng gần $\tfrac23$, $\tfrac13$ và $1$. Vậy $\tfrac23+\tfrac13=1$ không phải là chuyện tình cờ.

Rồi ông mang ra vô số giỏ. Giỏ thứ nhất vẫn đựng các chìa lẻ, giỏ thứ hai đựng $2,6,10$ và tiếp tục như vậy, giỏ thứ ba đựng $4,12,20$ và tiếp tục như vậy. Chìa nào cũng vào đúng một giỏ, và giỏ nào cũng có vô số chìa.

Giỏ thứ hai nặng bao nhiêu? Trong giỏ có $\tfrac14$, $\tfrac1{64}$, $\tfrac1{1024}$, cứ thế mãi, số sau bằng một phần mười sáu số trước. Vậy sau $\tfrac14$ là cả cái giỏ ấy lặp lại, chỉ nhẹ đi mười sáu lần. Gọi $s$ là phần nặng của giỏ thì $s=\tfrac14+\tfrac s{16}$, suy ra $s=\tfrac4{15}$. Cũng như thế, giỏ thứ nhất có $s=\tfrac12+\tfrac s4=\tfrac23$, giỏ thứ ba có $s=\tfrac1{16}+\tfrac s{256}=\tfrac{16}{255}$.

![Hình 5. Chìa của bảng chia đôi trong vô số cái giỏ. Ba giỏ đầu giữ 2/3, 4/15 và 16/255 của một cân.](figs/05-vi.svg)

Ba giỏ này cộng lại được $\tfrac{254}{255}$. Còn tất cả các giỏ?

*Không quá một cân.* Hãy lấy ba giỏ đầu, hay một trăm giỏ đầu, và bốc ở mỗi giỏ một nắm hữu hạn nặng gần bằng cả giỏ. Gộp các nắm lại vẫn chỉ là hữu hạn chìa, nên không quá một cân. Mà *gần bằng* thì muốn sát đến đâu cũng được, nên chính các giỏ ấy cũng không quá một cân.

*Không dưới một cân.* Một nghìn chìa đầu nặng gần một cân, và chúng nằm trong hữu hạn giỏ. Vậy các giỏ ấy ít nhất cũng nặng chừng đó. Lấy thêm chìa thì muốn gần một cân bao nhiêu cũng được.

Vậy các giỏ có tổng bằng $1$. Lập luận này không dùng đến cách chia chìa vào giỏ, và nếu bắt đầu từ một phần số chìa thì cũng làm y như thế. Đó là điều luật thứ ba.

Đi ngược lại cũng được. Nếu có người đem đến một xác suất cho mọi tập hợp phòng thì trong đó có con số cho từng phòng một, và ta treo con số ấy thành chì lên chìa. Tập hợp nào cũng là phép *hoặc* của các phòng trong đó, mà các phòng thì xếp được thành danh sách. Vậy theo điều luật thứ ba, xác suất của tập hợp là tổng số chì của nó. **Trên một danh sách, chỉ cần biết phần nặng của từng kết quả là biết hết**, và hỏi về tập hợp nào cũng được.

::: {.verse}
**Quả cân công bằng**

| Chìa nào cũng nặng như nhau,
| Nghìn chìa còn giữ, chìa sau rụng rời.
| Bỏ chì cho nhẹ, than ôi,
| Cộng đi cộng lại vẫn ngồi số 0.
| Chìa hơn chìa kém cũng xong,
| Treo bao nhiêu nữa, đinh trông vững vàng.
| Vô vàn chìa nối thành hàng,
| Gom chì vừa đúng, rõ ràng một cân.
:::

## Con đường đã đi

![Hình 6. Tấm bảng của ông Bodmur, từ cái đinh đến những cái giỏ.](figs/06-vi.svg)

Nửa đêm, có một vị khách rung chuông xin sữa. Đó là phòng $1$. Ông Bodmur bảo một lần thì chưa chứng tỏ điều gì, rồi đi hâm sữa.

Trên giá bên bếp có một cái ấm, giờ này đã nguội. Tối nào ấm cũng reo vào một lúc nào đó giữa tám giờ và chín giờ, trước tiếng cồng, và trong khách sạn không ai nói trước được là lúc nào. Oliver nhìn cái ấm và nghĩ đến tất cả các khoảnh khắc của nó. Cậu vẫn còn thừa ít chì. Một khoảnh khắc thì phải đeo bao nhiêu chì?

## Bí mật toán học

> Cho $\Omega$ là một tập hợp mà các phần tử xếp được thành danh sách, hữu hạn hay vô hạn. Cho mỗi kết quả $\omega$ một trọng số $p(\omega)\ge0$ sao cho
>
> $$\sum_{\omega\in\Omega}p(\omega)=1 .$$
>
> Với mỗi tập hợp $A\subseteq\Omega$, đặt
>
> $$\mathbb P(A)=\sum_{\omega\in A}p(\omega).$$
>
> Khi đó $\mathbb P$ thỏa mãn ba điều luật, và tập hợp $A$ nào cũng là một biến cố. Đây là một **không gian xác suất rời rạc**. Mọi xác suất trên tất cả các tập con của $\Omega$ đều do các trọng số như thế mà ra, với $p(\omega)=\mathbb P(\{\omega\})$.
>
> Cộng theo thứ tự nào cũng được, vì không trọng số nào dưới $0$: tổng trên $A$ là số nhỏ nhất không bé hơn tổng của bất kỳ phần hữu hạn nào của $A$.
>
> **Không có cách chọn công bằng.** Nếu $\Omega$ vô hạn thì các trọng số không thể bằng nhau hết. Nếu cùng bằng $0$ thì tổng là $0$. Nếu cùng bằng $c>0$ thì chỉ cần hơn $\dfrac1c$ kết quả là đã nặng hơn $1$.
>
> **Hai ví dụ** trên $1,2,3,\dots$:
>
> $$\sum_{n=1}^{\infty}\frac1{2^n}=1,\qquad \sum_{n=1}^{\infty}\frac1{n(n+1)}=1 .$$

Cách đọc các ký hiệu: $\omega$ là chữ ô-mê-ga nhỏ của tiếng Hy Lạp, chỉ một kết quả, còn $\Omega$ là tập hợp mọi kết quả. Dấu tổng có $\omega\in A$ bên dưới nghĩa là cộng trên các kết quả thuộc $A$, theo thứ tự nào cũng được. Phần nặng của một kết quả trong sách gọi là **trọng số**. *Rời rạc* nghĩa là gồm từng mảnh tách nhau, đếm được lần lượt, chứ không có ý chê là lộn xộn.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Phần nặng | Chì đeo trên chìa, gộp lại một cân | Tả mọi xác suất trên một danh sách |
| Không chọn đều được | Cái đinh và chìa số 1001 | Hỏi lại khi có người nói *một số bất kỳ* |
| Phần còn lại ở xa | Hai tấm bảng từ phòng 10 trở đi | Biết phía xa còn nặng bao nhiêu |
| Thứ tự tùy ý | Nhặt chìa trên sàn | Cộng theo cách nào tiện nhất |
| Những cái giỏ | Phòng lẻ, rồi 2, 6, 10 | Thấy vì sao điều luật thứ ba đúng |

## Thử nghĩ xem

1. Với bảng chậm, xác suất để chuông reo từ một trong các phòng $5$ đến $9$ là bao nhiêu?
2. Có người muốn treo $\tfrac c{3^n}$ lên các phòng $n=1,2,3,\dots$, tức là cục sau nặng bằng một phần ba cục trước. Số $c$ nào làm cho tất cả vừa đúng một cân?
3. Oliver nói: *Tôi chọn một số từ $1$ đến một nghìn, số nào cũng như nhau, rồi từ $1$ đến một triệu, rồi cao hơn mãi. Cuối cùng tôi có cách chọn công bằng giữa tất cả các số.* Xác suất của số $7$ thay đổi ra sao?

::: {.answers}
**Lời giải.** 1. Từ phòng $5$ trở đi là $\tfrac15$, từ phòng $10$ trở đi là $\tfrac1{10}$. Vậy các phòng ở giữa có $\tfrac15-\tfrac1{10}=\tfrac1{10}$. 2. $\tfrac13+\tfrac19+\tfrac1{27}+\cdots=\tfrac12$. Để thấy điều đó, hãy cắt dải giấy làm ba phần bằng nhau. Một phần cho phòng $1$, một phần để riêng, phần thứ ba lại cắt làm ba. Trong đó một phần cho phòng $2$, một phần để riêng, phần thứ ba cắt tiếp, cứ thế mãi. Lần nào các phòng cũng được đúng bằng phần để riêng, và cuối cùng dải giấy được chia hết. Vậy các phòng có một nửa, và $c=2$. 3. Xác suất ấy là $\tfrac1{1000}$, rồi một phần triệu, và chạy tới $0$. Số nào cũng thế. Rốt cuộc mọi số có xác suất $0$, và tổng là $0$ chứ không phải $1$. Lần chọn nào cũng công bằng, nhưng chúng không chạy tới một cách chọn nào cả.
:::

## Ghi chú lịch sử

**Một ví dụ không được công bố.** Khách sạn có vô hạn phòng xuất hiện trong các bài giảng của David Hilbert mùa đông 1924 đến 1925. Nếu khách sạn đã kín mà có khách mới đến, mỗi vị khách cũ chuyển sang phòng kế tiếp. Hilbert không công bố các bài giảng ấy, và với ông khách sạn chỉ là một ví dụ. Nhờ một cuốn sách của George Gamow in năm 1947 mà nhiều người biết đến nó. Nhà sử học Helge Kragh thoạt đầu tưởng Gamow là người nghĩ ra. Ông đã sửa lại điều này khi các bài giảng của Hilbert được in năm 2013. Khách sạn của ông Bodmur cùng một loại với khách sạn ấy, và các chìa khóa cho thấy một khách sạn như vậy không thể chia đều chuyện gọi sữa.

*Nguồn: Helge Kragh, "The True (?) Story of Hilbert's Infinite Hotel", arXiv 1403.0059.*

**Những trang đầu bị bẩn.** Năm 1881, nhà thiên văn Simon Newcomb viết một bài ngắn hai trang. Trong các cuốn bảng logarit, những trang đầu bẩn và sờn hơn những trang cuối, vậy là người ta tra các số bắt đầu bằng chữ số nhỏ nhiều hơn. Năm 1938, nhà vật lý Frank Benford cũng thấy như thế, và ông kiểm tra trên khoảng $20\,000$ số lấy từ hai mươi lĩnh vực. Ông không nhắc đến Newcomb. Vậy những con số lấy từ đời thật cũng không chia đều theo chữ số đầu tiên.

*Nguồn: Tariq Ahmad Mir và Marcel Ausloos, "Benford's law: a 'sleeping beauty' sleeping in the dirty pages of logarithmic tables", arXiv 1702.00554.*
