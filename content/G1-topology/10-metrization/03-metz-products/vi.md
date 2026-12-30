---
title: Nửa đêm trong cung điện
form: 2
quote: "Cái bàn của tôi dài bốn cái ngáp, sáng thứ Hai thì chỉ còn ba. Mét của các ông làm được thế không?"
by: "Bà bếp trong cung điện"
---

Thư của Bernard dài ba trang, mà trang thứ ba chỉ để xin lỗi về trang thứ hai. Ông là thủ thư, kiêm việc trông nom một cung điện có các phòng số $1,2,3,\dots$ và không có phòng cuối cùng. Phòng nào cũng treo một chiếc thước chỉ vừa với riêng phòng ấy. Phòng khách đo bằng mét, hành lang đo bằng con mèo, còn nhà bếp đo bằng cái ngáp, vì bà bếp chưa bao giờ có thứ gì dài hơn.

Bao nhiêu năm vẫn yên ổn. Rồi một hôm nhà vua hỏi so với đêm qua thì cung điện đã thay đổi bao nhiêu. Bernard cầm thước đi khắp lượt, phòng nào cũng có câu trả lời, nhưng không câu nào cùng đơn vị với câu nào. Giờ ông mong có một chiếc thước cho cả cung điện, và một con số cho mỗi đêm. Ông viết thêm rằng người đưa thư đã được dặn đứng chờ lấy thước.

Người đưa thư ngồi xuống bậc thềm. Hai đêm khác nhau ở vô hạn căn phòng, làm sao một con số nói được chúng cách nhau bao xa?

## Trong cung điện, thế nào là một điểm?

Oliver hỏi phải đo từ cửa nào đến cửa nào. Cô bé Alice đọc lại trang một. Có ai hỏi chuyện cửa đâu. Nhà vua không hỏi từ bếp lên gác mái bao xa, ngài hỏi từ hôm qua đến hôm nay bao xa.

Vậy cứ cho mỗi phòng có một đồ vật, và đúng nửa đêm thì ghi lại chỗ đứng của từng thứ: cây nến ở phòng $1$, chiếc dép ở phòng $2$, ấm trà ở phòng $3$, và cứ thế. Bản ghi dài ấy là một *trạng thái* của cung điện. Mỗi phòng góp vào đó một vị trí:

$$x=(x_1,x_2,x_3,\dots).$$

Gọi các phòng là $X_1,X_2,X_3,\dots$ thì tất cả những trạng thái có thể có họp thành một thành phố mới. Thành phố ấy gọi là **không gian tích**, viết là $\prod_nX_n$. Một điểm của không gian tích là trọn một nửa đêm.

![Hình 1. Hai nửa đêm ở năm phòng đầu tiên. Vòng tròn là đêm trước, chấm đặc là đêm sau.](figs/01-vi.svg)

Oliver muốn cộng lại. Cây nến xê dịch $3$ mét, chiếc dép $0{,}4$ con mèo, ấm trà đứng yên, quả địa cầu trong phòng bản đồ $0{,}8$ bước chân, cái chổi trên gác mái $2{,}5$ cán chổi. Cả thảy là $6{,}7$. Rồi cậu nhìn thấy phòng số sáu, phòng số bảy. Nếu phòng nào cũng có thứ xê dịch một đơn vị thì hóa đơn là $1+1+1+\cdots$, không ai trả nổi. Mà khoảng cách thì phải là một con số.

Từ chiếc thước làm bằng tranh, cậu đã học được một mẹo: cho phòng sau tính bằng nửa phòng trước. Riêng mẹo ấy chưa đủ. Nếu đồ vật ở phòng $n$ xê dịch $4^n$ đơn vị thì phòng $1$ vẫn góp $\frac12\cdot4=2$, phòng $2$ góp $\frac14\cdot16=4$, phòng $3$ góp $\frac18\cdot64=8$, và hóa đơn còn dài ra nhanh hơn trước.

## Chiếc thước dài đúng một đơn vị

Với những khách như thế, ông Nagata có sẵn một chiếc thước ngắn. Trong khoảng đến $1$, thước ngắn nói y như thước dài. Xa hơn nữa thì thước ngắn gọi tất cả là $1$. Viết bằng ký hiệu là $\min(d,1)$, số nhỏ hơn trong hai số $d$ và $1$. Khi ấy $0{,}4$ vẫn là $0{,}4$, còn $3$ thành $1$, và $400$ cũng thành $1$.

Ta dễ nghĩ chiếc thước như vậy sẽ làm hỏng căn phòng. Dẫu sao thì chiếc thước ấy còn không phân biệt nổi $3$ mét với $400$ mét. Nhưng các tập mở có hỏi gì đến chuyện xa đâu. Một tập là mở nếu quanh mỗi nơi trong tập có một quả cầu nằm gọn bên trong, mà quả cầu nhỏ đến đâu cũng được. Những quả cầu bán kính không quá $1$ thì thước dài hay thước ngắn đều vẽ ra y hệt nhau. Vì thế hai chiếc thước có cùng các tập mở, và thước ngắn vẫn vừa với căn phòng.

Thước ngắn cũng giữ lời hứa về đường vòng. Nếu một chặng của đường vòng đã bị cắt còn $1$, thì cả đường vòng tính ít nhất là $1$, mà không khoảng cách nào lớn hơn thế. Nếu không chặng nào bị cắt thì lời hứa cũ là đủ.

![Hình 2. Chiếc thước ngắn. Đến 1 thì thước ngắn nói giống thước dài, sau đó lúc nào cũng nói 1.](figs/02-vi.svg)

Giờ hai mẹo đi cùng nhau. Phòng nào cũng nhận một chiếc thước ngắn trước, rồi mới nhận trọng số $\frac12,\frac14,\frac18,\dots$ của mình:

$$D(x,y)=\tfrac12\min(d_1(x_1,y_1),1)+\tfrac14\min(d_2(x_2,y_2),1)+\tfrac18\min(d_3(x_3,y_3),1)+\cdots$$

Ở đây $d_n$ là chiếc thước của phòng $n$. Hóa đơn cho hai đêm trông như sau:

| Phòng | Đồ vật | Xê dịch | Cắt ở 1 | Trọng số | Góp vào hóa đơn |
|---|---|---:|---:|---:|---:|
| 1, phòng khách | cây nến | 3 | 1 | 1/2 | 0,5 |
| 2, hành lang | chiếc dép | 0,4 | 0,4 | 1/4 | 0,1 |
| 3, nhà bếp | ấm trà | 0 | 0 | 1/8 | 0 |
| 4, phòng bản đồ | quả địa cầu | 0,8 | 0,8 | 1/16 | 0,05 |
| 5, gác mái | cái chổi | 2,5 | 1 | 1/32 | 0,03125 |

Năm phòng này góp $0{,}68125$. Tất cả những phòng sau phòng số năm chỉ thêm được nhiều nhất là $\frac1{64}+\frac1{128}+\cdots=\frac1{32}$. Vậy từ nửa đêm trước đến nửa đêm sau, cung điện thay đổi ít nhất $0{,}681$ và nhiều nhất $0{,}713$. Đêm có náo loạn đến mấy cũng không tính quá $1$.

![Hình 3. Tờ hóa đơn. Thanh nhạt là mức cao nhất mỗi phòng được tính, phần đậm là mức đã tính.](figs/03-vi.svg)

## Chiếc kim không ai để ý

Trang hai của lá thư kể về chiếc đồng hồ trong đại sảnh, và chính vì trang này mà sau đó Bernard phải xin lỗi. Đồng hồ có vô hạn mặt số, mỗi mặt một kim, và khi tính giờ thì kim sau chỉ đáng nửa kim trước. Kim số $40$ đã đứng im bốn mươi năm nay. Giáo sư Abel phát hiện ra vào buổi chiều duy nhất có người ngồi đếm. Suốt ngần ấy năm chẳng ai lỡ chuyến tàu nào, cũng chẳng bát súp nào bị nguội.

::: {.verse}
**Chiếc kim thứ bốn mươi**

| Đồng hồ vô số chiếc kim,
| Cái kim bốn chục nằm im lâu rồi.
| Bốn mươi năm đứng một nơi,
| Chẳng ai than thở nửa lời với vua.
|
| "Kim đầu là nửa," lính thưa,
| "Kim sau một nửa kim vừa kể ra.
| Bốn mươi lần nửa, còn là
| Muỗi kêu xóm dưới, ai mà nghe đâu."
:::

![Hình 4. Chiếc đồng hồ trong đại sảnh. Kim sau nặng bằng nửa kim trước. Kim số 40 muốn chỉ đâu thì chỉ.](figs/04-vi.svg)

Kim số $40$ có trọng số $\frac1{2^{40}}$, nhỏ hơn $0{,}000\,000\,000\,001$. Ai vặn riêng kim này thì cũng không làm đồng hồ xê dịch quá chừng ấy. Nếu hai trạng thái giống nhau ở $N$ phòng đầu thì khoảng cách giữa chúng nhiều nhất là $\frac1{2^N}$, dù ở những phòng còn lại có xảy ra chuyện gì.

Trong đời thường, "gần như cũ" nghĩa là không có gì thay đổi nhiều. Trong cung điện, "gần" đòi hỏi ít hơn: chỉ mấy phòng đầu là hầu như không đổi. Còn ở gác mái xa tít, có khi ai đó đã lật tung mọi thứ.

Đấy có phải chỉ là tật của chiếc thước ông Nagata làm không? Không, chính cung điện cũng hiểu chữ "gần" như thế. Các tập mở của cung điện có từ trước mọi chiếc thước. Ta ra yêu cầu ở *hữu hạn* phòng, chẳng hạn "chiếc dép xê dịch chưa đến $0{,}1$, quả địa cầu xê dịch chưa đến $1$". Mọi trạng thái đáp ứng các yêu cầu ấy họp thành một tập mở, còn ở những phòng khác xảy ra chuyện gì cũng được. Các tập mở khác đều ghép từ những tập như vậy. Vậy đứng trong một tập mở thì bao giờ cũng nêu được yêu cầu ở hữu hạn phòng, sao cho trạng thái nào đáp ứng cũng ở trong tập mở ấy. Lại có hai phép thử, và chiếc thước qua được cả hai.

*Phép thử thứ nhất: ra yêu cầu ở vài phòng, có quả cầu nào đáp ứng trọn không?* Ta yêu cầu chiếc dép ở phòng $2$ xê dịch chưa đến $0{,}1$. Phòng này có trọng số $\frac14$, nên ta lấy quả cầu bán kính $\frac14\cdot0{,}1=0{,}025$. Nếu chiếc dép xê dịch từ $0{,}1$ trở lên thì riêng phòng này đã tính $0{,}025$, và trạng thái ấy không nằm trong quả cầu. Nếu có yêu cầu ở năm phòng, ta lấy số nhỏ nhất trong năm bán kính. Với vô hạn yêu cầu thì có thể không có số nào nhỏ nhất, nhưng cung điện không ra vô hạn yêu cầu.

*Phép thử thứ hai: cho một quả cầu, yêu cầu ở vài phòng có đủ để không ra khỏi nó không?* Lấy bán kính $\frac14$. Từ phòng thứ tư trở đi, tất cả các phòng gộp lại chỉ nặng $\frac18$. Vậy ta yêu cầu ba phòng đầu, phòng nào cũng xê dịch chưa đến $\frac18$, còn các phòng khác thì mặc. Khi ấy hóa đơn chưa đến $\frac18+\frac18=\frac14$. (Quanh một trạng thái khác trong quả cầu thì ta dùng phần bán kính còn lại, như với những bức tranh.)

Vậy chiếc thước vừa. Nếu mỗi phòng $1,2,3,\dots$ đều có thước thì cả cung điện cũng có.

## Ngọn đèn đi dọc hành lang

Oliver cho rằng trọng số chỉ là mẹo của người giữ sổ. Muốn tránh hóa đơn vô hạn, cậu bảo, cứ bỏ hết trọng số rồi lấy số lớn nhất trong các khoảng cách đã cắt. (Nếu không có số lớn nhất, như với $\frac12,\frac23,\frac34$ và cứ thế, thì lấy con số mà chúng leo dần tới.) Số này cũng không bao giờ quá $1$. Alice đòi một cung điện để thử, đơn giản nhất mà vẫn vô hạn: mỗi phòng một ngọn đèn, chỉ có bật hoặc tắt.

Có một đêm mọi đèn đều tắt. Những đêm sau đó, đêm nào cũng có đúng một ngọn đèn sáng, đêm $1$ là đèn phòng $1$, đêm $2$ là đèn phòng $2$, và cứ thế. Ánh đèn đi dọc hành lang. Những đêm ấy cách cung điện tối om bao xa?

| Đêm | Đèn sáng | Có trọng số | Độ lệch lớn nhất |
|---:|---:|---:|---:|
| 1 | 1 | 1/2 | 1 |
| 2 | 2 | 1/4 | 1 |
| 3 | 3 | 1/8 | 1 |
| 4 | 4 | 1/16 | 1 |
| $n$ | $n$ | $1/2^n$ | 1 |

![Hình 5. Ánh đèn đi xa dần. Với chiếc thước có trọng số, cung điện mỗi đêm một tối hơn, còn với chiếc thước kia thì lúc nào cũng là 1.](figs/05-vi.svg)

Cung điện đứng về phía trọng số. Cứ kể tên bao nhiêu phòng tùy thích, miễn là hữu hạn, thế nào cũng đến một đêm ánh đèn đã qua hết, và từ đó những phòng ấy tối mãi. Vậy các đêm mỗi lúc một gần cung điện tối om. Chiếc thước của Oliver thì không nhận ra. Theo thước ấy, trạng thái nào khác cũng cách trạng thái tối om đúng $1$. Vậy quả cầu bán kính $1$ quanh trạng thái tối om chẳng có ai khác ở trong, và một mình trạng thái này sẽ là một tập mở. Trong cung điện thì không phải vậy. Tập mở nào chứa trạng thái tối om cũng chứa mọi trạng thái tối ở một số hữu hạn phòng nào đó, nên chứa cả những đêm có một ngọn đèn sáng. Chiếc thước không trọng số thuộc về một thành phố có danh sách tập mở khác.

## Mỗi điểm một căn phòng

Giờ thì Oliver có thứ để bỏ vào hộp. Cậu viết *Cắt ở 1, rồi chia đôi mãi* lên một tấm thẻ và thả vào. Cung điện to đến mấy cứ việc đến, cậu bảo.

Alice chỉ ra tủ kính, nơi chiếc thước học trò của cậu đang nằm. Trên mép thước có các điểm, mọi điểm từ $0$ đến $1$, đâu phải chỉ những điểm có vạch. Cô muốn một cung điện có mỗi điểm ấy một căn phòng, và mỗi phòng một ngọn đèn.

Oliver đi tìm trọng số. Phòng $\frac12$ có thể nhận trọng số $\frac12$. Nhưng như ta đã thấy ở những bức tranh, một ki-lô-gam chỉ chia được cho một danh sách đánh số, thêm nữa là không được, mà các điểm trên mép thước thì không danh sách đánh số nào ghi hết, cũng như nhà ở phố Mũi Tên. Thế nào cũng có những phòng trọng số $0$, đèn trong đó sáng mà không ai hay. Vậy công thức này hỏng. Nhưng biết đâu có một chiếc thước khác hẳn, một chiếc chưa ai nghĩ ra?

Giả sử có, và chiếc thước ấy vừa. Quanh trạng thái tối om, ta lấy các quả cầu bán kính $1,\frac12,\frac13$ và cứ thế, rồi cử đến mỗi quả cầu một người gác cổng. Quả cầu nào cũng là một tập mở chứa trạng thái tối om. Vậy có hữu hạn phòng sao cho trạng thái nào tối ở cả những phòng ấy thì nằm trong quả cầu. Người gác số $k$ có một mẩu giấy ghi những phòng ấy cho quả cầu của mình. Thấy chúng tối thì ông cho trạng thái đi vào, và chiếc thước có hình thù ra sao cũng thế, ông không hỏi đến phòng nào khác.

Giờ ta chép nối các mẩu giấy lại, của người gác số $1$ trước, rồi đến của người gác số $2$. Ta được một danh sách phòng có đánh số. Các điểm trên mép thước nhiều quá, danh sách không ghi hết được, nên có một phòng không nằm trên mẩu giấy nào. Alice thắp đèn trong phòng ấy.

![Hình 6. Mỗi người gác có một mẩu giấy ghi hữu hạn điểm trên mép thước. Ngọn đèn màu cam sáng trong một phòng không có trên mẩu giấy nào.](figs/06-vi.svg)

Người gác số $1$ không phản đối. Người gác số $2$ cũng không, và những người sau cũng vậy. Thế là trạng thái này nằm trong mọi quả cầu. Khoảng cách từ đó đến trạng thái tối om nhỏ hơn $1$, nhỏ hơn $\frac12$, nhỏ hơn mọi số $\frac1k$, vậy khoảng cách ấy bằng $0$. Nhưng có một ngọn đèn đang sáng, mà hai trạng thái khác nhau thì không được có khoảng cách $0$. Cung điện này không có chiếc thước nào, có trọng số hay không cũng thế. Tấm thẻ lại phải lấy ra khỏi hộp.

Xét về mặt khác thì cung điện ấy đâu ra đấy: nó **compact**. Nghĩa là hễ có một họ tập mở không bỏ sót điểm nào thì chỉ cần giữ lại hữu hạn tập trong họ là đã không sót điểm nào. Theo định lý Tychonoff, nếu phòng nào cũng compact thì cả cung điện cũng compact, có bao nhiêu phòng cũng vậy. Compact và có thước là hai tính chất khác nhau:

| Cung điện | Compact? | Có thước vừa? |
|---|---|---|
| 10 phòng, mỗi phòng một ngọn đèn, 1024 trạng thái | có | có |
| Các phòng $1,2,3,\dots$, mỗi phòng một ngọn đèn | có | có |
| Các phòng $1,2,3,\dots$, mỗi phòng là một đường thẳng dài vô tận | không | có |
| Mỗi điểm trên mép thước một phòng, mỗi phòng một ngọn đèn | có | không |

Những phòng mà bên trong không gì xê dịch được thì vô hại, vì chúng góp $0$ vào mọi hóa đơn. Có bao nhiêu phòng như thế cũng được. Chỉ những phòng có từ hai trạng thái trở lên mới phải ghi được hết vào một danh sách đánh số.

## Con đường đã đi

![Hình 7. Từ nhiều chiếc thước đến một chiếc, rồi đến cung điện không có thước nào.](figs/07-vi.svg)

Người đưa thư nhận một gói gồm một chiếc thước ngắn và một bảng trọng số. Bên dưới, ông Nagata chép kèm nội quy:

::: {.verse}
**Nội quy cung điện**

| Phòng nào cũng cắt thước
| Dài nhất là một thôi.
| Phòng sau tính một nửa
| Phòng vừa mới tính rồi.
|
| Mấy phòng đầu quyết định
| Thế nào gọi là gần.
| Phòng xa dù bừa bộn
| Cứ thế nhẹ dần dần.
|
| Khi phòng nhiều hơn sổ,
| Ghi mãi vẫn sót phòng,
| Đèn phòng kia vẫn sáng,
| Giở sổ, tìm hoài công.
:::

Nhà vua có con số của mình và lấy làm hài lòng. Nhưng những phòng xa nhất giờ đã nhẹ đến mức chẳng ai buồn ghé nhìn. Ngay tối hôm ấy, ở một phòng như thế, một cái sọt giấy bắt đầu bốc khói, và cung điện kêu cứu. Tiếng kêu hơi to, nên mọi đội cứu hỏa trong vương quốc đều nghe thấy, mà có tới vô hạn đội. Làm sao để ngần ấy người đến giúp mà trước mỗi cánh cửa chỉ có vài đội?

## Bí mật toán học

> **Tích đếm được:** cho các không gian metric $(X_n,d_n)$ với $n=1,2,3,\dots$. Trên $X=\prod_nX_n$, công thức $D(x,y)=\sum_{n=1}^\infty2^{-n}\min(d_n(x_n,y_n),1)$ là một metric, và metric này cho đúng tô pô tích. Vậy tích đếm được của các không gian khả metric là khả metric.
>
> **Cắt thước:** $\min(d,1)$ là một metric có cùng các tập mở với $d$.
>
> **Các phòng xa:** nếu $x_n=y_n$ với mọi $n\le N$ thì $D(x,y)\le2^{-N}$.
>
> **Quá nhiều phòng:** nếu $I$ không đếm được và mỗi $X_i$ là một không gian Hausdorff có ít nhất hai điểm thì $\prod_{i\in I}X_i$ không thỏa tiên đề đếm được thứ nhất tại điểm nào, nên không khả metric. Chẳng hạn $\{0;\,1\}^{[0;\ 1]}$ là compact và Hausdorff mà không khả metric.

"Đếm được" nghĩa là đánh số được các nhân tử, còn "không đếm được" nghĩa là không danh sách $1,2,3,\dots$ nào ghi hết. Chữ $i$ là tên một phòng, và $I$ là tập tất cả các tên ấy. Ký hiệu $\{0;\,1\}^{[0;\ 1]}$ chỉ cung điện của Alice: mỗi điểm của $[0;\ 1]$ một ngọn đèn, mỗi đèn hai trạng thái $0$ và $1$. Lân cận của một điểm là tập chứa một tập mở quanh điểm ấy. "Thỏa tiên đề đếm được thứ nhất" nghĩa là mỗi điểm có một danh sách lân cận đánh số, sao cho tập mở nào chứa điểm ấy cũng chứa trọn một lân cận trong danh sách.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Một điểm của không gian tích | Một nửa đêm: mỗi phòng một vị trí | Coi vô hạn thứ là một điểm |
| $\min(d,1)$ | Chiếc thước dài đúng một đơn vị | Chặn những khoảng cách lớn mà giữ nguyên các tập mở |
| $D=\sum2^{-n}\min(d_n,1)$ | Hóa đơn cho mọi phòng, không bao giờ quá 1 | Gộp một danh sách thước thành một chiếc |
| Tô pô tích | Yêu cầu ở hữu hạn phòng | Thử xem thước có vừa không |
| Các phòng xa thì nhẹ | Kim số 40 của chiếc đồng hồ | Nhìn mấy phòng đầu mà biết thế nào là gần |
| Tích không đếm được | Ngọn đèn trong căn phòng không có trên mẩu giấy nào | Chứng tỏ không chiếc thước nào vừa |

## Thử nghĩ xem

1. Trong cung điện mà mỗi phòng $1,2,3,\dots$ có một ngọn đèn, trạng thái chỉ có đèn $2$ và đèn $3$ sáng cách trạng thái tối om bao xa? Còn trạng thái mọi đèn đều sáng?
2. Bernard mê uống trà, nên ông cho nhà bếp, tức phòng $3$, trọng số $\frac12$ và phòng khách trọng số $\frac18$. Chiếc thước mới có còn vừa với cung điện không?
3. Theo thước $D$, hai đêm cách nhau chưa đến $\frac1{32}$. Có thể nói gì về cây nến ở phòng $1$?

::: {.answers}
**Lời giải.** 1. Trạng thái đầu cách $\frac14+\frac18=\frac38$, trạng thái sau cách $\frac12+\frac14+\frac18+\cdots=1$. 2. Có. Các khoảng cách thay đổi, nhưng phòng nào cũng vẫn có trọng số lớn hơn $0$, và các phòng xa gộp lại vẫn nhẹ đến mức nào tùy ý. Hai phép thử chỉ đòi hỏi có thế. 3. Cây nến xê dịch chưa đến $\frac1{16}$ mét. Riêng phòng $1$ đã tính một nửa khoảng cách đã cắt, mà một nửa ấy nhỏ hơn $\frac1{32}$.
:::

## Ghi chú lịch sử

**Ý tưởng bị ngờ vực.** Đến năm 1926, Andrei Tikhonov (tên ông còn được viết là Tychonoff) đã tìm ra tô pô của không gian tích. Lúc ấy ông còn là sinh viên ở Moskva. Một tập mở chỉ ra yêu cầu ở hữu hạn phòng, mọi phòng khác đều tự do. Về sau Pavel Aleksandrov nhớ lại rằng ông đã đón định nghĩa này với lòng ngờ vực. Những lân cận to lớn như thế, chỉ khác cả không gian ở hữu hạn tọa độ, thì làm sao nói được điều gì cốt yếu về không gian tích? Nhưng chọn như vậy là đúng. Nhờ định nghĩa ấy, Tikhonov chứng minh được rằng tích của một họ bất kỳ các không gian compact là compact. Ngọn đèn đi dọc hành lang cho thấy điều đó ở cỡ nhỏ. Ánh đèn xa tắt dần chính vì các phòng xa được tự do.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Andrei Nikolaevich Tikhonov", MacTutor.*
