---
title: Không có gì, và cái kế tiếp
form: 2
quote: "Tôi đã giao một món chẳng có gì, đúng hẹn, còn nguyên vẹn, và tôi cần một chữ ký."
by: "Bác đánh xe, trước cổng của bãi đất trống"
---

Sáng thứ Hai, một chiếc xe ngựa dừng trước một cánh cổng ở Vương quốc Vì Sao, và bác đánh xe dỡ xuống một chiếc hộp gỗ. Hộp rỗng, và cả chuyến hàng chỉ có vậy. Sau cánh cổng là một bãi đất trống, không nhà, không lối đi, không một bóng cây. Giữa bãi cắm một tấm biển: NƠI ĐÂY SẼ MỌC LÊN THÀNH PHỐ CỦA NHỮNG CON SỐ. Người đốc công, một bà gầy gò giắt hai cây bút chì trên hai vành tai, ghi vào sổ "một hộp, bên trong không có gì", rồi ký nhận.

Cô bé Alice và cậu bạn Oliver bước qua cổng, mang theo một câu hỏi từ Chương 10. Ở đó họ đã đếm những phòng khách sạn và những điệu trống nhiều vô tận, và đến cánh cửa cuối cùng thì có người hỏi: số là gì, và ai làm ra con số đầu tiên? Tờ lệnh của bà đốc công cũng ghi đúng chuyện ấy: *Hãy dựng các con số. Chưa nói được một vật làm bằng gì thì chưa được dùng vật ấy.*

Oliver muốn giúp, bèn biếu bà một con số 3. Bà hỏi nó làm bằng gì. Cậu há miệng ra, rồi ngậm lại. Từ một chiếc hộp rỗng, ta dựng được gì?

## Mỗi nhà một chiếc hộp

Alice nhìn vào trong hộp. Hộp rỗng có một điểm rất tiện: không ai phải hỏi trong đó đựng gì. Cô viết $0$ lên nắp.

Bà đốc công cho lấy thêm một hộp mới, miễn là có người nói được chính xác phải bỏ gì vào đó. Bây giờ Alice nói được rồi. Trong hộp kế tiếp, cô đặt một bản sao của hộp $0$, và viết $1$ lên nắp. Trong hộp sau đó, cô đặt bản sao của hộp $0$ và hộp $1$. Lần nào cũng một cách làm như nhau: **hộp kế tiếp chứa mọi thứ mà hộp vừa rồi chứa, và chứa thêm chính hộp vừa rồi.**

![Hình 1. Bốn chiếc hộp, làm toàn bằng hộp. Mỗi hộp kế tiếp chứa bản sao của mọi hộp đứng trước.](figs/01-vi.svg)

| Hộp | Bên trong có gì | Có mấy thứ, đếm như ở trường |
|---|---|---:|
| $0$ | không có gì | 0 |
| $1$ | hộp $0$ | 1 |
| $2$ | hộp $0$, hộp $1$ | 2 |
| $3$ | hộp $0$, hộp $1$, hộp $2$ | 3 |
| $4$ | hộp $0$, hộp $1$, hộp $2$, hộp $3$ | 4 |

Vậy đây là một con số $3$, và Alice nói được nó làm bằng gì. Họ xếp các hộp thành một hàng trên bãi đất, lợp cho mỗi hộp một mái, và gọi chúng là nhà. Từ mỗi nhà, họ vẽ một mũi tên sang nhà kế tiếp. Nhà ở đầu nhọn của mũi tên mang **số liền sau** của nhà ở gốc mũi tên. "Liền sau" chỉ là cách nói trong sách của hai chữ "kế tiếp".

## Ba con phố hỏng

Oliver lấy một tờ giấy và viết bản thiết kế cho cả con phố: *Có một nhà số 0. Mỗi nhà có đúng một nhà kế tiếp.* Cậu nghĩ thế là đủ, và đã định ký tên. Bà đốc công bảo cậu vẽ thử một con phố theo đúng bản ấy. Cậu hào phóng vẽ hẳn ba con phố. Rồi chú mèo Euclid ra đi thử từng phố, lúc nào cũng đi theo mũi tên.

![Hình 2. Ba con phố đều đúng theo bản của Oliver. Ở phố thứ ba, dãy nhà phía sau không có nhà đầu tiên, và kéo dài về cả hai phía.](figs/02-vi.svg)

Ở phố vòng tròn, Euclid đi ba bước đã về lại nhà số $0$. Ở phố thòng lọng, chú không bao giờ gặp lại nhà số $0$, nhưng qua nhà số $1$ lần thứ hai, rồi lần thứ ba. Còn ở phố cuối, chú đi mãi dọc dãy trước mà không sao tới được dãy phía sau, dù mùi chuột từ đó bay ra thơm phức.

Mỗi con phố làm hỏng một điều mà ta vẫn ngầm trông đợi ở các con số. Vì thế bà đốc công viết ra ba quy tắc, mỗi quy tắc chặn một con phố.

| Quy tắc | Nói bằng lời | Con phố bị chặn |
|---|---|---|
| 1 | Hai nhà khác nhau không bao giờ có chung nhà kế tiếp | thòng lọng: nhà $0$ và nhà $3$ cùng dẫn tới nhà $1$ |
| 2 | Nhà số $0$ không phải là nhà kế tiếp của nhà nào | vòng tròn: nhà $2$ dẫn về nhà $0$ |
| 3 | Một nhóm nhà có nhà số $0$, và hễ có một nhà thì có cả nhà kế tiếp, là nhóm gồm mọi nhà | dãy phía sau: dãy trước là một nhóm như thế mà chưa gồm mọi nhà |

Quy tắc 3 thoạt nghe hơi lạ, nhưng ta đã gặp nó ở Chương 7, chỗ những ngọn đèn đặt dọc cầu thang. Nếu ngọn đèn đầu tiên cháy, và ngọn đèn nào cháy cũng thắp ngọn kế tiếp, thì mọi ngọn đèn đều cháy. Quy tắc này nói rằng ngoài những nhà mà ngọn lửa ấy đi tới, không còn nhà nào khác. Đó là quy tắc **quy nạp**.

Không bỏ được quy tắc nào trong ba quy tắc. Thòng lọng giữ được quy tắc 2 và 3, vòng tròn giữ được quy tắc 1 và 3, còn con phố có dãy phía sau giữ được quy tắc 1 và 2. Trong lúc mọi người vẽ, Alice viết vào mặt sau tờ giấy giao hàng:

::: {.verse}
**Mèo đi xem phố**

| Phố đầu cong một vòng,
| Ba bước về nhà cũ.
| Mèo ta thấy mất công,
| Nằm lăn ra đường ngủ.
|
| Phố hai trông thẳng hàng,
| Mèo đi qua vài cửa,
| Một, hai, ba, rõ ràng,
| Rồi một, hai, ba nữa.
|
| Phố ba có hai dãy,
| Dãy sau chuột rất đông.
| Mèo đi hoài, đi mãi,
| Mỏi chân đành về không.
|
| Phố tốt dài hun hút,
| Mỗi cửa gặp một lần.
| Không dãy sau, không chuột,
| Mèo ngồi liếm bàn chân.
:::

## Bốn nhà có đủ không?

Tờ lệnh không ghi thành phố cần bao nhiêu nhà. Oliver đề nghị bốn nhà. Bốn nhà, mỗi nhà một mũi tên đi ra, và đủ cả ba quy tắc: bạn có vẽ được các mũi tên không? *Hãy thử giữ cả ba quy tắc cùng một lúc, và đoán trước xem có làm được không.*

::: {.play #four-doors}
![Hình 3. Bốn ngôi nhà. Từ mỗi nhà phải có một mũi tên đi ra, và nó được dừng ở bất cứ nhà nào trong bốn nhà.](figs/03-vi.svg)

Trên giấy: sau mỗi nhà, hãy ghi số của nhà mà mũi tên dừng lại, rồi thử ba quy tắc. Nếu mũi tên từ 0, 1, 2, 3 dừng ở 1, 2, 3, 0 thì hỏng quy tắc 2. Nếu dừng ở 1, 2, 3, 1 thì hỏng quy tắc 1. Hãy thử thêm hai cách của riêng bạn rồi mới đọc tiếp.
:::

Không làm được, và lý do rất ngắn. Bốn nhà có bốn mũi tên. Theo quy tắc 1, bốn mũi tên dừng ở bốn nhà khác nhau. Theo quy tắc 2, không mũi tên nào dừng ở nhà số $0$. Vậy bốn mũi tên cần bốn chỗ khác nhau, mà chỉ còn ba chỗ: $1$, $2$ và $3$.

![Hình 4. Bốn mũi tên mà chỉ có ba chỗ được dừng. Mũi tên nhiều hơn chỗ thì phải có hai mũi tên chung một chỗ, như mười ba chiếc ô cắm vào mười hai giá ở Chương 10.](figs/04-vi.svg)

Lý do ấy không cần tới con số bốn. Với mười nhà thì có mười mũi tên và chín chỗ. Oliver đề nghị bao nhiêu nhà thì cũng thiếu đúng một chỗ. Vậy con phố nào giữ quy tắc 1 và 2 cũng không bao giờ chỉ có hữu hạn nhà. Ta gọi đó là phố vô tận.

Có một điều mà bà không lấy ra được từ ba quy tắc. Chúng nói một con phố như thế phải ra sao. Chúng không hứa rằng thật có một con phố như thế, đủ mọi nhà ngay từ đầu. Bà ghi vào tờ lệnh: "Một con phố vô tận, tạm tin." Trong cuốn sách này ta cũng làm như vậy. Lý thuyết tập hợp cũng lấy điều ấy làm một trong những giả thiết đầu tiên.

## Thay biển số cũng được

Bác thợ sơn treo nhầm biển lên các nhà: $0$, $2$, $4$, $6$ và cứ thế. Có phải phá phố đi không? Nhà đầu tiên mang biển $0$, và "kế tiếp" bây giờ nghĩa là số trên biển thêm hai. Cả ba quy tắc vẫn giữ nguyên. Cả con phố bắt đầu bằng biển $1$ cũng giữ được cả ba, miễn là ta hiểu "nhà số $0$" trong các quy tắc là "nhà đầu tiên".

![Hình 5. Một con phố với ba bộ biển số. Nhà nào cũng có nhà kế tiếp, và ba quy tắc không thấy có gì khác.](figs/05-vi.svg)

Vậy ba quy tắc không để ý đến biển số, cũng không để ý trong hộp có gì. Chúng chỉ tả cái khuôn: có một nhà đầu, và luôn có nhà kế tiếp. Điều gì chứng minh được chỉ từ ba quy tắc thì đúng cho mọi con phố giữ ba quy tắc ấy. Một con phố như thế gọi là một **hệ Peano**, và ba quy tắc ấy là **hệ tiên đề Peano**. Tiên đề là một câu mà ta thỏa thuận với nhau sẽ lấy làm chỗ bắt đầu.

## Bánh mì cho con phố vô tận

Thợ xây cần bánh mì. Nhà số $0$ được một ổ, và mỗi nhà kế tiếp được gấp đôi nhà ngay trước. (Số bánh thì cũng đếm bằng những con số đã học ở trường. Trên bãi đất chưa ai dựng được phép "gấp đôi".) Phố vô tận thì tưởng phải có tờ danh sách vô tận, vậy mà chỉ cần hai dòng: *Nhà 0 được 1. Nhà kế tiếp được gấp đôi.*

| Nhà | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| Số ổ bánh | 1 | $2\cdot1=2$ | $2\cdot2=4$ | $2\cdot4=8$ | $2\cdot8=16$ |

Một quy tắc kiểu này gọi là **định nghĩa đệ quy**: nó nói lúc đầu có gì, và mỗi giá trị sinh ra từ giá trị ngay trước như thế nào. Trên con phố của ta, hai dòng ấy cho mỗi nhà một số bánh, không bao giờ cho hai số. Trên những con phố của Oliver thì không được như vậy.

![Hình 6. Cũng hai dòng ấy, trên con phố tốt và trên phố vòng tròn. Phố vòng tròn đòi nhà số 0 vừa nhận 1 ổ vừa nhận 8 ổ.](figs/06-vi.svg)

Ở phố vòng tròn, nhà $2$ được 4 ổ, nên nhà kế tiếp của nó được 8 ổ. Nhưng đó lại là nhà $0$, vốn đã có 1 ổ. Ở phố thòng lọng, nhà $1$ được 2 ổ theo nhà $0$, và được 16 ổ theo nhà $3$, vì nhà $3$ có 8 ổ. Còn ở dãy phía sau thì chẳng nhà nào được báo mình có bao nhiêu. Vậy lại cần đủ cả ba quy tắc. Chứng minh đầy đủ rằng mỗi nhà có một câu trả lời, và chỉ một, dùng cả ba quy tắc, và cần cả một trang giấy với chút kiên nhẫn. Nó nằm ở Mục 11.1 của cuốn cẩm nang, còn ở đây ta tạm tin.

## Con đường đã đi

![Hình 7. Cái gì dựa trên cái gì. Con phố dựa trên chiếc hộp, hai chữ "kế tiếp" và một điều tạm tin. Ba quy tắc nói con phố ấy phải ra sao, và định nghĩa đệ quy cần đến cả ba.](figs/07-vi.svg)

Buổi tối, bà đốc công kiểm lại vật liệu: một chiếc hộp rỗng và hai chữ "kế tiếp". Oliver đi dọc con phố mới, bắt đầu từ nhà số $3$, qua hai cửa nữa thì dừng ở nhà số $5$. Cậu bảo mình vừa làm phép tính $3+2$.

Bà đốc công lật tờ giấy giao hàng, đọc cả hai mặt, và không tìm thấy chữ "cộng" nào.

::: {.verse}
**Tờ giấy giao hàng**

| Hộp này rỗng, đã ký tên,
| Kèm từ "kế tiếp" viết bên lề này.
| Phố không có cuối: từ nay
| Ta đành tin tạm, ghi ngay rõ ràng.
| Lật hai mặt giấy, tìm sang,
| Tìm về chẳng thấy một hàng "cộng" đâu.
| Ai cần cộng, hãy cùng nhau
| Dựng từ những thứ ban đầu đã giao.
:::

Vậy phép cộng làm bằng gì?

## Bí mật toán học

> Một **hệ Peano** là một tập hợp $P$ có một phần tử $0$ và một hàm $s\colon P\to P$, gọi là hàm số liền sau, sao cho
>
> 1. nếu $s(m)=s(n)$ thì $m=n$,
> 2. $s(n)\ne0$ với mọi $n$ trong $P$,
> 3. nếu một tập hợp $S\subset P$ chứa $0$, và hễ chứa $n$ thì chứa $s(n)$, thì $S$ là cả $P$.
>
> Ta lấy một hệ như thế và gọi nó là $\mathbb N$. Ta viết $1=s(0)$, $2=s(1)$, $3=s(2)$ và cứ thế.
>
> **Định lý đệ quy.** Cho tập hợp $X$, phần tử $a$ của $X$ và hàm $g\colon X\to X$. Khi đó có đúng một hàm $f\colon\mathbb N\to X$ thỏa mãn $f(0)=a$ và $f(s(n))=g(f(n))$ với mọi $n$.

Cách đọc các ký hiệu: $\mathbb N$ là tập hợp các số tự nhiên, và trong cuốn sách này $0$ cũng là số tự nhiên. Chữ $s$ lấy từ "successor", trong tiếng Anh nghĩa là "số liền sau", và $s(n)$ đọc là "số liền sau của $n$". Dòng $s\colon P\to P$ nghĩa là $s$ nhận một phần tử của $P$ và trả lại một phần tử của $P$. Dấu $S\subset P$ nghĩa là phần tử nào của $S$ cũng nằm trong $P$, và $S$ có thể là cả $P$. Trong chuyện bánh mì, $a$ là $1$, $g$ là "lấy gấp đôi", còn $f(n)$ là số ổ bánh của nhà $n$, nên $f(3)=8$.

Những chiếc hộp trong truyện là một cách để có một hệ như thế: $0$ là tập rỗng, còn $s(n)$ là tập hợp $n$ thêm chính tập hợp $n$ làm một phần tử nữa. Quy tắc 3 dùng được ngay: mỗi số hoặc là $0$, hoặc là số liền sau của một số nào đó. Hãy gom nhà số $0$ và mọi nhà là nhà kế tiếp của một nhà nào đó. Nhóm ấy có nhà số $0$, và hễ có một nhà thì có cả nhà kế tiếp của nó. Vậy theo quy tắc 3, nhóm ấy gồm mọi nhà.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Số 0 | Chiếc hộp rỗng | Bắt đầu bằng thứ không cần vật liệu |
| Số liền sau | Mũi tên sang nhà kế tiếp | Làm ra mọi số còn lại |
| Ba quy tắc | Thòng lọng, vòng tròn, dãy phía sau | Chặn từng con phố hỏng |
| Số nhà không bao giờ hữu hạn | Bốn mũi tên, ba chỗ | Biết con phố là vô tận |
| Hệ Peano | Một con phố, nhiều bộ biển số | Chứng minh một lần cho mọi phố như thế |
| Định nghĩa đệ quy | Hai dòng chia bánh mì | Dặn được cả con phố vô tận |

## Thử nghĩ xem

1. Một con phố chỉ có một nhà, và mũi tên của nhà ấy quay về chính nó. Con phố này làm hỏng quy tắc nào trong ba quy tắc?
2. Lấy những nhà mang biển $1,2,3$ và cứ thế, với nhà $1$ là nhà đầu. Bây giờ có người xây thêm nhà $0$ ở phía trước, có mũi tên tới nhà $1$, nhưng nhà đầu vẫn là nhà $1$. Lần này hỏng những quy tắc nào?
3. Nhà số $0$ được 5 ổ bánh, và mỗi nhà kế tiếp được hơn nhà ngay trước 3 ổ. Nhà số $4$ được mấy ổ?

::: {.answers}
**Lời giải.** 1. Chỉ hỏng quy tắc 2, vì nhà đầu là nhà kế tiếp của chính nó. Quy tắc 1 vẫn giữ, vì không có hai nhà nào khác nhau. Quy tắc 3 cũng giữ, vì nhóm nào có nhà đầu thì đã gồm mọi nhà. 2. Hỏng quy tắc 2, vì nhà đầu $1$ bây giờ là nhà kế tiếp của nhà $0$. Hỏng cả quy tắc 3: các nhà từ $1$ trở đi là một nhóm có nhà đầu, và hễ có một nhà thì có nhà kế tiếp, mà nhà $0$ không nằm trong nhóm ấy. 3. Các nhà được $5$, $8$, $11$, $14$ rồi $17$ ổ, nên nhà số $4$ được $17$ ổ.
:::

## Ghi chú lịch sử

**Một tập sách mỏng bằng tiếng Latin.** Năm 1889, Giuseppe Peano, sinh ở Cuneo nước Ý, công bố các quy tắc của số tự nhiên trong một cuốn sách nhỏ có tên *Arithmetices principia, nova methodo exposita*, nghĩa là "Các nguyên lý của số học, trình bày theo một phương pháp mới". Ông viết bằng tiếng Latin, và theo tiểu sử mà chúng tôi dùng, chưa ai tìm được lý do nào thỏa đáng cho việc đó. Tiểu sử ấy dẫn lời một học giả: có lẽ đây là việc làm lãng mạn duy nhất trong cả sự nghiệp khoa học của ông. Về sau Peano còn đi xa hơn và đề nghị một ngôn ngữ riêng, là tiếng Latin bỏ hết ngữ pháp. Bản in cuối cùng của bộ công thức đồ sộ của ông viết bằng ngôn ngữ ấy, và ít người dùng. Còn các quy tắc về số thì đến nay vẫn được dùng, và mang tên ông.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Giuseppe Peano", MacTutor History of Mathematics, Đại học St Andrews.*
