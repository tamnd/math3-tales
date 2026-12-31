---
title: Tấm biển chỉ đường không nói dối
form: 2
quote: "Chẳng ai đọc tôi khi giày còn khô."
by: "Tấm biển chỉ đường ở ngã ba"
---

Oliver chọn con đường bên trái vì trời đang nắng, và đi đến bước thứ mười một thì nước tràn vào giày.

Cậu quay lại ngã ba, dốc giày xuống bãi cỏ rồi nhìn lên tấm biển. *Nếu trời mưa thì đường bên trái ngập nước,* biển ghi như vậy. Oliver nhìn trời xanh ngắt. Cậu nhìn con đường, có một con vịt đang bơi trên đó. Rồi cậu lấy phấn viết thêm mấy chữ thật to ở phía dưới: BIỂN NÀY NÓI DỐI.

"Vì sao?" cô Vernaxa hỏi.

Trời không mưa mà đường vẫn ngập. Oliver thấy thế là đủ. Cô Vernaxa thì thấy thế là đủ để bực mình, nhưng chưa đủ để bảo ai là kẻ nói dối. Trên con mương phía xa có người quên đóng cống, cô kể, nên nước tràn xuống đường. Tấm biển chỉ nói về những ngày mưa. Hôm nay là ngày không mưa, và về một ngày như thế, tấm biển chưa hề nói nửa lời.

![Hình 1. Ngã ba lúc giữa trưa. Trời nắng, mà đường bên trái ngập nước.](figs/01-vi.svg)

## Khi nào thì thất hứa?

Giả sử Alice hứa: "Nếu trời mưa thì mình sẽ mang ô cho cậu." Hôm nào thì Alice thất hứa? Trời mưa và cô bé mang ô tới thì tốt quá rồi. Trời mưa mà cô bé tới tay không, Oliver có quyền trách. Còn trời không mưa thì mang ô hay để ô ở nhà đều được, cậu chẳng trách vào đâu được.

Với tấm biển cũng có bốn loại ngày như thế.

| Trời mưa | Đường bên trái ngập | Tấm biển có thất hứa không? |
|:---:|:---:|---|
| có | có | không |
| có | không | **có** |
| không | có | không, và đó là hôm nay |
| không | không | không |

Gặp ba loại ngày kia, tấm biển vẫn giữ lời. Chỉ một loại biến tấm biển thành kẻ nói dối: ngày mưa mà đường vẫn khô. Ai muốn mắng tấm biển thì phải tìm ra một ngày như vậy.

Câu có dạng "nếu $p$ thì $q$" gọi là một **phép kéo theo**. Câu ấy chỉ sai trong một trường hợp, khi $p$ đúng mà $q$ sai. Trong ba trường hợp còn lại, câu ấy đúng. Người ta viết $p\Rightarrow q$, đọc là "nếu p thì q" hoặc "p kéo theo q". Phần $p$ đứng sau chữ "nếu" là **giả thiết**, phần $q$ đứng sau chữ "thì" là **kết luận**.

Vậy với riêng một ngày, tấm biển là một phép kéo theo $p\Rightarrow q$, và ngày ấy quyết định $p$, $q$ đúng hay sai. Còn cả tấm biển thì nói nhiều hơn: ngày nào cũng $p\Rightarrow q$. Chỉ cần một ngày trái lời là đủ để tấm biển sai.

![Hình 2. Bốn loại ngày. Tấm biển chỉ thất hứa vào một loại.](figs/02-vi.svg)

::: {.verse}
**Lời tấm biển**

| Tôi đây chỉ nói ngày mưa,
|     Còn ngày nắng ráo, tôi chưa nói gì.
| Nắng mà ngập nước, lạ chi,
|     Giày ai có ướt cũng vì nước mương.
| Ngày mưa mà ráo mặt đường,
|     Tìm ra rồi hãy khắp phường chê tôi.
| Còn hôm nay nắng, xin thôi,
|     Đọc cho đúng chữ, đừng bồi thêm chi.
:::

## Sao lại "đúng" mà không phải "chưa biết"?

Oliver xỏ lại giày. Cậu chịu rằng tấm biển không nói dối. Nhưng hôm nay tấm biển cũng đã được thử đâu, vậy sao lại bảo câu ấy đúng? Biết đâu vào ngày không mưa, câu ấy chẳng có giá trị nào cả.

Hãy xem một câu nói về số: *Với mọi số nguyên $n$: nếu $n>2$ thì $n^2>4$.* Số nguyên là các số $0$, 1, 2, 3 và cứ thế tiếp, cùng với các số đối của chúng. Ai cũng đồng ý với câu này. Câu này đúng, và đúng vì một lý do rõ ràng. Nếu $n$ lớn hơn 2 thì $n\cdot n$ lớn hơn $2\cdot n$, mà $2\cdot n$ lại lớn hơn $2\cdot2=4$. Nhưng "mọi" là không trừ số nào, nên phần đứng sau dấu hai chấm cũng phải đúng với cả những số không lớn hơn 2. Alice thử ba số. Với số cuối, hãy nhớ rằng $(-3)\cdot(-3)=9$.

| $n$ | $n>2$ | $n^2>4$ | Nếu $n>2$ thì $n^2>4$ |
|---:|:---:|:---:|:---:|
| 3 | Đ | Đ, $9>4$ | Đ |
| 1 | S | S, $1>4$ là sai | Đ |
| $-3$ | S | Đ, $9>4$ | Đ |

Số 1 là ngày không mưa cũng không ngập, còn $-3$ là ngày giống hôm nay, không mưa mà ngập. Chỉ cần một trong các hàng này có chữ S ở cột cuối thì cả câu đã sai, dù chẳng có số nào làm trái lời hứa. Người ta quy ước như vậy, chỉ sai khi $p$ đúng mà $q$ sai, là để một chữ "nếu" nói được về mọi số cùng một lúc. Những số mà câu ấy không nhắm tới thì không làm câu ấy sai.

![Hình 3. Các số nguyên từ -5 đến 5. Không số nào có dấu ở trên mà thiếu dấu ở dưới, và câu ấy chỉ hứa có thế.](figs/03-vi.svg)

Có một điều mới nghe thì lạ. Phép kéo theo không hề nói rằng việc này gây ra việc kia. Câu *Nếu 7 là số chẵn thì mặt trăng làm bằng súp* là câu đúng, vì 7 không phải số chẵn. Chẳng ai cần đến câu ấy, nhưng quả chuông trên bảng chỉ nhìn đèn thôi. Trên con đường này cũng vậy, nước đến từ con mương chứ đâu phải từ mây.

## Vòng nhỏ nằm trong vòng lớn

Cô Vernaxa có một cuốn sổ, ngày nào cô cũng ghi trời có mưa không và đường có ngập không. Cuốn sổ ấy vẽ thành hình được. Mọi ngày mưa nằm trong một vòng, mọi ngày ngập nằm trong một vòng khác. Tấm biển nói rằng không ngày mưa nào nằm ngoài vòng ngập. Nói cách khác, vòng mưa nằm trọn trong vòng ngập.

![Hình 4. Tấm biển vẽ thành hình. Hôm nay nằm trong vòng lớn nhưng ở ngoài vòng nhỏ.](figs/04-vi.svg)

Trong sổ của cô không có ngày nào mưa mà đường khô. Đó là điều tốt cho tấm biển, nhưng một cuốn sổ ghi những ngày đã qua không chứng minh được gì cho những ngày sắp tới. Với các số thì ta làm được hơn thế, như vừa thấy ở trên, vì ở đó có một lý do chung cho mọi số.

Bây giờ bạn cũng tìm được chỗ sai đã làm ướt giày của Oliver. Cậu đã nghĩ thế này:

1. Nếu trời mưa thì đường bên trái ngập nước.
2. Trời không mưa.
3. Vậy đường bên trái không ngập nước.

Dòng 1 và dòng 2 đều đúng. Dòng 3 thì không suy ra được từ hai dòng ấy. Một điểm nằm ngoài vòng nhỏ vẫn có thể nằm trong vòng lớn, và Oliver đã đứng đúng chỗ đó, ngập cả hai chân.

## Đọc ngược câu

Vừa lúc ấy giáo sư Abel đi tới, trông thấy nước, bèn giương ô lên. "Đường ngập thế này," ông nói, "vậy là trời đã mưa."

Ông đã đọc ngược tấm biển: nếu đường ngập thì trời mưa. Đó là một câu khác, $q\Rightarrow p$, gọi là **mệnh đề đảo** của $p\Rightarrow q$. Tấm biển không hứa câu ấy, và với riêng ngày hôm nay thì câu ấy sai. Với các số thì thấy ngay chỗ khác nhau. Câu *Nếu một số chia hết cho 4 thì số đó chẵn* là đúng, vì $4\cdot k=2\cdot(2\cdot k)$. Mệnh đề đảo là *Nếu một số chẵn thì số đó chia hết cho 4*, và số 6 cho thấy câu này sai. Với một câu nói về mọi số, chỉ cần một số như thế là đủ.

Mấy chữ "chỉ khi" là cái bẫy nổi tiếng ở chỗ này. Trong ga có treo nội quy: *Hành khách chỉ được lên tàu khi có vé.* Hai chữ "chỉ" và "khi" đứng xa nhau, nhưng gộp lại vẫn là "chỉ khi": ai lên tàu thì có vé, tức là lên tàu $\Rightarrow$ có vé. Câu ấy không nói rằng cứ có vé là được lên, vì biết đâu đó là vé năm ngoái. Trong những câu như thế, "khi" cũng có nghĩa là "nếu". Câu *$p$ khi $q$* là *nếu $q$ thì $p$*. Vậy chữ "khi", hay "nếu", đứng trước giả thiết, còn "chỉ khi", hay "chỉ nếu", đứng trước kết luận.

Còn ba cách nói nữa. Có vé là **điều kiện cần** để lên tàu, vì thiếu vé thì không ai được lên. Có vé chưa phải là **điều kiện đủ**, vì riêng tấm vé có thể vẫn chưa đủ. Còn chia hết cho 4 là điều kiện đủ để là số chẵn, vì không cần thêm gì nữa. Sau cùng, "trừ khi" nghĩa là "nếu không". *Ta ăn ngoài vườn, trừ khi trời mưa* nghĩa là: nếu trời không mưa thì ta ăn ngoài vườn. Trời mưa thì ăn ở đâu, câu ấy không nói.

![Hình 5. Các số từ 0 đến 12 trong hai vòng. Số 6 là số chẵn mà không chia hết cho 4.](figs/05-vi.svg)

Có lúc cả hai chiều đều đúng. Một số tự nhiên có chữ số tận cùng là $0$ khi số ấy chia hết cho 10, và cũng chỉ khi số ấy chia hết cho 10. Nhìn $730=73\cdot10$ là thấy cả hai chiều: có thừa số 10 thì cuối số có chữ số $0$, và cuối số có chữ số $0$ thì tách ra được thừa số 10. Chữ "khi" cho một chiều, chữ "chỉ khi" cho chiều kia. Người ta nói gộp là "$p$ **khi và chỉ khi** $q$" và viết $p\Leftrightarrow q$.

| $p$ | $q$ | $p\Rightarrow q$ | $q\Rightarrow p$ | $p\Leftrightarrow q$ |
|:---:|:---:|:---:|:---:|:---:|
| Đ | Đ | Đ | Đ | Đ |
| Đ | S | S | Đ | S |
| S | Đ | Đ | S | S |
| S | S | Đ | Đ | Đ |

Câu ban đầu và mệnh đề đảo khác nhau ở hai hàng giữa. Mũi tên hai chiều đúng ở những hàng mà $p$ và $q$ có cùng giá trị. Mũi tên này cần hai lý do, mỗi chiều một lý do, và người ta rất hay quên lý do thứ hai. Câu "$x^2=1$ khi và chỉ khi $x=1$" trông thật hiền lành, cho tới lúc có người thay $x$ bằng $-1$, vì $(-1)\cdot(-1)=1$.

Oliver vừa lau xong vết phấn trên tấm biển thì những giọt mưa đầu tiên rơi xuống. Mưa ào ào suốt mười phút. Giáo sư Abel đứng khô ráo dưới ô, rất hài lòng với cách suy luận của mình, dù cách ấy vẫn sai như cũ.

## Con đường đã đi

![Hình 6. Một mũi tên, mệnh đề đảo, và mũi tên hai chiều ghép từ cả hai. Câu *p chỉ khi q* là một cách nói khác của mũi tên thứ nhất.](figs/06-vi.svg)

::: {.verse}
**Mũi tên một chiều**

| Mũi tên từ chữ "nếu"
| Bay thẳng tới chữ "thì",
| Bay về thì chưa chắc,
| Phải xem lại đường đi.
|
| Chỉ gãy vào một ngày:
| "Nếu" đúng mà "thì" sai.
| "Nếu" chưa đúng thì nghỉ,
| Chẳng nợ nần gì ai.
|
| Muốn đi về hai lối
| Phải đủ hai mũi tên,
| Mỗi chiều một lý do,
| Chiều về, xin đừng quên.
:::

Phía sau ngã ba, đất đã thành bùn, và trong bùn có một tấm biển khác nằm úp mặt. Chữ trên biển trôi hết cả. Bên cạnh vẫn còn một tấm biển nữa đang đứng, và cô Vernaxa bảo rằng xưa nay hai tấm vẫn nói cùng một điều bằng lời khác nhau. Nói "cùng một điều" thì dễ. Nhưng làm sao xoay ngược một chữ "nếu" mà vẫn giữ nguyên mọi điều câu ấy nói?

## Bí mật toán học

> **Định nghĩa.** **Phép kéo theo** $p\Rightarrow q$ sai khi $p$ đúng và $q$ sai. Trong ba trường hợp còn lại, phép kéo theo đúng.
>
> **Định nghĩa.** **Mệnh đề đảo** của $p\Rightarrow q$ là $q\Rightarrow p$. Đó là hai mệnh đề khác nhau.
>
> **Định nghĩa.** **Phép tương đương** $p\Leftrightarrow q$ đúng khi $p$ và $q$ có cùng giá trị. Viết như vậy cũng là viết $(p\Rightarrow q)\land(q\Rightarrow p)$.
>
> **Những cách nói khác của $p\Rightarrow q$.** $p$ chỉ khi $q$. Hễ $p$ thì $q$. $p$ là **điều kiện đủ** của $q$. $q$ là **điều kiện cần** của $p$.
>
> **Trừ khi.** *$p$ trừ khi $q$* nghĩa là *nếu không $q$ thì $p$*, tức là $\lnot q\Rightarrow p$.
>
> **Quy ước.** Trong một định nghĩa, chữ "nếu" có nghĩa là "khi và chỉ khi".

Mũi tên hai chiều đọc là "khi và chỉ khi". Nói thêm về quy ước cuối: câu "một số gọi là số chẵn nếu số đó chia hết cho 2" cũng nói luôn rằng ngoài ra không số nào khác được gọi là số chẵn.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Phép kéo theo, $p\Rightarrow q$ | Lời hứa về những ngày mưa | Nói về mọi trường hợp có $p$, và chỉ về những trường hợp ấy |
| Chỉ sai trong một trường hợp | Trời mưa mà đường khô | Biết phải đi tìm trường hợp nào |
| Khi "nếu" nói về mọi trường hợp | Vòng nhỏ nằm trọn trong vòng lớn | Nhìn giả thiết và kết luận như hai chỗ trên hình |
| Mệnh đề đảo, $q\Rightarrow p$ | Chiếc ô của giáo sư | Nhắc rằng câu ấy cần lý do riêng |
| Chỉ khi | Tấm vé ở cửa tàu | Tìm ra đầu nhọn của mũi tên |
| Khi và chỉ khi, $p\Leftrightarrow q$ | Mỗi chiều một mũi tên | Để định nghĩa, và để thay điều kiện này bằng điều kiện khác |

## Thử nghĩ xem

1. Trên cửa bếp có ghi: "Nếu đèn sáng thì bác đầu bếp ở nhà." Trong bốn trường hợp, trường hợp nào làm câu ấy sai? Bây giờ đèn tắt. Bạn biết gì về bác đầu bếp?
2. Câu "Nếu một số chia hết cho 6 thì số đó chia hết cho 3" có đúng không? Hãy viết mệnh đề đảo. Mệnh đề đảo có đúng không?
3. Viết lại thành "nếu, thì": (a) "Con chỉ được ăn bánh khi đã rửa tay." (b) "Tàu chạy lúc nửa đêm, trừ khi đèn đỏ sáng."

::: {.answers}
**Lời giải.** 1. Đèn sáng mà bác đầu bếp đi vắng. Nếu đèn tắt thì bạn chẳng biết gì về bác cả, vì biết đâu bác đang ngồi trong bóng tối. 2. Đúng, vì $6\cdot k=3\cdot(2\cdot k)$. Mệnh đề đảo là "Nếu một số chia hết cho 3 thì số đó chia hết cho 6", và số 9 cho thấy câu này sai. 3. (a) Nếu con được ăn bánh thì con đã rửa tay. (b) Nếu đèn đỏ không sáng thì tàu chạy lúc nửa đêm.
:::

## Ghi chú lịch sử

**Cuộc cãi nhau rất cũ về chữ "nếu".** Các nhà logic Hy Lạp xưa đã tranh cãi về chữ "nếu". Philo dạy rằng một câu như thế chỉ sai trong một trường hợp, khi mở đầu bằng điều đúng mà kết thúc bằng điều sai, và đó chính là bảng trong chuyện này. Diodorus Cronus đòi nhiều hơn: không khi nào câu ấy được phép mở đầu đúng mà kết thúc sai. Với Philo, câu "nếu là ban ngày thì là ban đêm" đúng vào ban đêm, vì lúc ấy phần mở đầu sai. Với Diodorus câu này không đúng, vì cứ đến ban ngày là câu ấy sai. Một chữ "nếu" nói về mọi số cùng lúc thì không cho phép ngoại lệ nào, gần giống điều Diodorus đòi hỏi.

*Nguồn: "Dialectical School", Stanford Encyclopedia of Philosophy.*

**Người Thợ Mũ biết mệnh đề đảo.** Trong "Alice's Adventures in Wonderland" của Lewis Carroll, cô Alice kia bảo rằng "tôi nghĩ sao nói vậy" với "tôi nói sao nghĩ vậy" thì cũng là một. Người Thợ Mũ đáp: vậy khác nào bảo "tôi thấy mọi thứ tôi ăn" với "tôi ăn mọi thứ tôi thấy" cũng là một. Hai câu ấy là một phép kéo theo và mệnh đề đảo. Một đằng là: nếu tôi ăn thì tôi thấy. Đằng kia là: nếu tôi thấy thì tôi ăn.

*Nguồn: Lewis Carroll, "Alice's Adventures in Wonderland", chương VII, Project Gutenberg.*
